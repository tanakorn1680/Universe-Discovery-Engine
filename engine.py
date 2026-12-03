#!/usr/bin/env python3
"""Discovery Engine V0 -- event-sourced, resumable, no LLM anywhere.

Missions (env DE_MISSION): ising (default) | potts3 | pca. State lives in ./state for ising and
./state-<mission> otherwise (override with DE_STATE). Commands:
  plan       decide the next experiments and enqueue them (logged with a reason)
  work       run queued jobs; safe to kill at any moment, resume by running again
  analyze    estimate, test, write report.md
  verify     check the hash chain and every artifact hash
  status     queue summary
  selftest   null / planted / known-answer / crash-resume / second-engine tests
"""
import argparse
import hashlib
import json
import math
import os
import platform
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ProcessPoolExecutor, as_completed

import numpy as np

MISSIONS = {
    "ising": {"label": "Ising 2D", "sub": "ising2d", "q": None,
              "coarse": [round(1.8 + 0.1 * k, 4) for k in range(13)], "span": 0.2,
              "r2": (1.8, 2.3, 3.0), "known": (2.0 / math.log(1.0 + math.sqrt(2.0)), 1.75, 0.125)},
    "potts3": {"label": "Potts q=3 2D", "sub": "potts", "q": 3,
               "coarse": [round(0.7 + 0.05 * k, 4) for k in range(13)], "span": 0.1,
               "r2": (0.7, 1.0, 1.3), "known": (1.0 / math.log(1.0 + math.sqrt(3.0)), 26.0 / 15.0, 2.0 / 15.0)},
}
BIG_SIZES = (64, 128)
RULES = list(range(32))  # symmetric totalistic noisy-CA family: 5 free bits
MISSIONS["pca"] = {"label": "noisy CA family (32 symmetric rules)", "sub": "pca", "q": None, "multi": True,
                   "coarse": [round(0.025 * k, 4) for k in range(1, 17)], "span": 0.06, "divT": False,
                   "budget": {8: (200, 2000), 16: (300, 3000), 32: (400, 4000), 64: (500, 8000), 128: (800, 20000)},
                   "known": None}
MISSION = os.environ.get("DE_MISSION", "ising")
M = MISSIONS[MISSION]
STATE = os.environ.get("DE_STATE", "state" if MISSION == "ising" else f"state-{MISSION}")
REPORT = os.environ.get("DE_REPORT", "report.md" if MISSION == "ising" else f"report-{MISSION}.md")


def use_mission(name):
    global MISSION, M
    MISSION, M = name, MISSIONS[name]
MAX_ATTEMPTS = 3
LEASE_SECONDS = float(os.environ.get("DE_LEASE", "300"))
ONSAGER_TC = 2.0 / math.log(1.0 + math.sqrt(2.0))  # used ONLY for after-the-fact comparison
SIZES = (8, 16, 32)
BUDGET = {8: (300, 4000), 16: (500, 5000), 32: (800, 6000)}  # (burn-in, measured sweeps)
COARSE = MISSIONS["ising"]["coarse"]  # used by selftest only


# ---------------------------------------------------------------- utilities
def sha(x):
    if isinstance(x, str):
        x = x.encode()
    return hashlib.sha256(x).hexdigest()


def canon(o):
    return json.dumps(o, sort_keys=True, separators=(",", ":"))


def code_hash():
    with open(os.path.abspath(__file__), "rb") as f:
        return sha(f.read())[:16]


# ---------------------------------------------------------- append-only log
class Log:
    """Hash-chained JSONL event log + content-addressed artifact store."""

    def __init__(self, state=None):
        self.dir = state or STATE
        self.path = os.path.join(self.dir, "events.jsonl")
        self.art = os.path.join(self.dir, "artifacts")
        os.makedirs(self.art, exist_ok=True)
        self.events = self._load()
        self.seq = self.events[-1]["seq"] if self.events else 0
        self.prev = self.events[-1]["hash"] if self.events else "0" * 64

    def _load(self):
        if not os.path.exists(self.path):
            return []
        with open(self.path, "rb") as f:
            data = f.read()
        lines = [ln for ln in data.split(b"\n") if ln.strip()]
        events, torn = [], False
        for i, ln in enumerate(lines):
            try:
                events.append(json.loads(ln))
            except json.JSONDecodeError:
                if i == len(lines) - 1:  # torn final write after a crash: drop it
                    torn = True
                else:
                    raise
        if torn or (data and not data.endswith(b"\n")):
            with open(self.path, "wb") as f:
                for e in events:
                    f.write((canon(e) + "\n").encode())
        return events

    def append(self, etype, payload):
        self.seq += 1
        body = {"seq": self.seq, "ts": round(time.time(), 3), "type": etype,
                "payload": payload, "prev": self.prev}
        body["hash"] = sha(canon(body))
        with open(self.path, "ab") as f:
            f.write((canon(body) + "\n").encode())
            f.flush()
            os.fsync(f.fileno())
        self.events.append(body)
        self.prev = body["hash"]
        return body

    def put_artifact(self, obj):
        data = canon(obj)
        h = sha(data)
        p = os.path.join(self.art, h + ".json")
        if not os.path.exists(p):
            tmp = p + ".tmp"
            with open(tmp, "w") as f:
                f.write(data)
            os.replace(tmp, p)
        return h

    def get_artifact(self, h):
        with open(os.path.join(self.art, h + ".json")) as f:
            return json.load(f)


def verify_chain(events):
    prev = "0" * 64
    for i, e in enumerate(events, 1):
        rest = {k: v for k, v in e.items() if k != "hash"}
        if e["seq"] != i or e["prev"] != prev or sha(canon(rest)) != e["hash"]:
            return False, i
        prev = e["hash"]
    return True, len(events)


def verify_artifacts(log):
    bad = []
    for e in log.events:
        if e["type"] == "JobCompleted":
            h = e["payload"]["artifact"]
            p = os.path.join(log.art, h + ".json")
            if not os.path.exists(p):
                bad.append((h, "missing"))
            else:
                with open(p) as f:
                    if sha(f.read()) != h:
                        bad.append((h, "hash mismatch"))
    return bad


# ------------------------------------------------------------- job queue
def project(events):
    """Current job table, rebuilt from the log. No other state exists."""
    jobs = {}
    for e in events:
        t, p = e["type"], e["payload"]
        if t == "JobEnqueued":
            jobs.setdefault(p["job_id"], {"spec": p["spec"], "state": "queued", "attempt": 0,
                                          "expiry": 0.0, "artifact": None})
        elif t == "JobLeased":
            j = jobs[p["job_id"]]
            j.update(state="leased", expiry=p["expiry"], attempt=j["attempt"] + 1)
        elif t == "JobCompleted":
            jobs[p["job_id"]].update(state="done", artifact=p["artifact"])
        elif t == "JobFailed":
            jobs[p["job_id"]].update(state="queued", error=p["error"])
    return jobs


def make_spec(J, L, T, seed, engine="fast", rule=None):
    burn, sweeps = M.get("budget", BUDGET).get(L, (500, 5000))
    spec = {"sub": M["sub"], "engine": engine, "J": J, "L": L, "T": round(float(T), 4),
            "seed": seed, "burn": burn, "sweeps": sweeps}
    if M["q"]:
        spec["q"] = M["q"]
    if rule is not None:
        spec["rule"] = rule
    return spec


def enqueue(log, specs):
    jobs = project(log.events)
    n = 0
    for spec in specs:
        jid = sha(canon(spec))[:16]
        if jid not in jobs:
            log.append("JobEnqueued", {"job_id": jid, "spec": spec})
            jobs[jid] = None
            n += 1
    return n


def runnable(log, reclaim, limit):
    now = time.time()
    out = []
    for jid, j in project(log.events).items():
        if j["attempt"] >= MAX_ATTEMPTS:
            continue
        if j["state"] == "queued" or (j["state"] == "leased" and (reclaim or j["expiry"] < now)):
            out.append((jid, j["spec"]))
            if len(out) >= limit:
                break
    return out


def work(log, budget, parallel, reclaim, owner="worker"):
    t0, done = time.time(), 0
    with ProcessPoolExecutor(max_workers=parallel) as ex:
        while time.time() - t0 < budget:
            batch = runnable(log, reclaim, parallel)
            if not batch:
                break
            futs = {}
            for jid, spec in batch:
                log.append("JobLeased", {"job_id": jid, "owner": owner,
                                         "expiry": time.time() + LEASE_SECONDS})
                futs[ex.submit(run_spec, spec)] = jid
            for fut in as_completed(futs):
                jid = futs[fut]
                try:
                    h = log.put_artifact(fut.result())
                    log.append("JobCompleted", {"job_id": jid, "artifact": h})
                    done += 1
                except Exception as err:  # recorded, never hidden
                    log.append("JobFailed", {"job_id": jid, "error": repr(err)[:300]})
    return done


# ------------------------------------------------------------ simulators
def _observe(s):
    n = s.size
    e = -float((s * (np.roll(s, -1, 0) + np.roll(s, -1, 1))).sum()) / n
    return e, float(s.sum()) / n


def sim_fast(L, T, J, burn, sweeps, rng):
    """Checkerboard Metropolis, vectorised. Needs even L, periodic boundary."""
    s = np.ones((L, L), dtype=np.int8)
    ii, jj = np.indices((L, L))
    masks = [((ii + jj) % 2) == 0, ((ii + jj) % 2) == 1]
    bJ = J / T
    e, m = np.empty(sweeps), np.empty(sweeps)
    for t in range(burn + sweeps):
        for mk in masks:
            nb = np.roll(s, 1, 0) + np.roll(s, -1, 0) + np.roll(s, 1, 1) + np.roll(s, -1, 1)
            dE = 2 * s * nb
            flip = mk & (rng.random((L, L)) < np.exp(-bJ * dE))
            s = np.where(flip, -s, s)
        if t >= burn:
            e[t - burn], m[t - burn] = _observe(s)
    return e, m


def sim_ref(L, T, J, burn, sweeps, rng):
    """Reference engine: plain single-spin Metropolis, typewriter order. Slow, readable."""
    s = [[1] * L for _ in range(L)]
    bJ = J / T
    acc = {4: math.exp(-4 * bJ), 8: math.exp(-8 * bJ)}
    n = L * L
    e, m = np.empty(sweeps), np.empty(sweeps)
    for t in range(burn + sweeps):
        u = rng.random(n).tolist()
        k = 0
        for i in range(L):
            row, up, dn = s[i], s[(i - 1) % L], s[(i + 1) % L]
            for j in range(L):
                dE = 2 * row[j] * (up[j] + dn[j] + row[(j - 1) % L] + row[(j + 1) % L])
                if dE <= 0 or u[k] < acc[dE]:
                    row[j] = -row[j]
                k += 1
        if t >= burn:
            M = sum(map(sum, s))
            E = -sum(s[i][j] * (s[(i + 1) % L][j] + s[i][(j + 1) % L])
                     for i in range(L) for j in range(L))
            e[t - burn], m[t - burn] = E / n, M / n
    return e, m


def sim_null(L, T, J, burn, sweeps, rng):
    """Null substrate: independent random spins, no interaction, no transition."""
    e, m = np.empty(sweeps), np.empty(sweeps)
    for a in range(0, sweeps, 500):
        b = min(sweeps, a + 500)
        S = (rng.integers(0, 2, size=(b - a, L, L), dtype=np.int8) * 2 - 1).astype(np.int8)
        e[a:b] = -(S * (np.roll(S, -1, 1) + np.roll(S, -1, 2))).sum(axis=(1, 2)) / (L * L)
        m[a:b] = S.sum(axis=(1, 2)) / (L * L)
    return e, m


def _potts_obs(s, q):
    n = s.size
    eq = int((s == np.roll(s, -1, 0)).sum()) + int((s == np.roll(s, -1, 1)).sum())
    f = np.bincount(s.ravel(), minlength=q).max() / n
    return -eq / n, (q * f - 1.0) / (q - 1.0)


def sim_potts(L, T, J, burn, sweeps, rng, q):
    """q-state Potts, checkerboard Metropolis. Energy = -J * (# equal neighbour bonds)."""
    s = np.zeros((L, L), dtype=np.int8)
    ii, jj = np.indices((L, L))
    masks = [((ii + jj) % 2) == 0, ((ii + jj) % 2) == 1]
    bJ = J / T
    e, m = np.empty(sweeps), np.empty(sweeps)
    for t in range(burn + sweeps):
        for mk in masks:
            nbs = (np.roll(s, 1, 0), np.roll(s, -1, 0), np.roll(s, 1, 1), np.roll(s, -1, 1))
            new = rng.integers(0, q, size=(L, L), dtype=np.int8)
            dn = sum((x == new).astype(np.int8) for x in nbs) - sum((x == s).astype(np.int8) for x in nbs)
            acc = rng.random((L, L)) < np.exp(bJ * dn)
            s = np.where(mk & acc, new, s)
        if t >= burn:
            e[t - burn], m[t - burn] = _potts_obs(s, q)
    return e, m


def sim_potts_ref(L, T, J, burn, sweeps, rng, q):
    """Reference Potts engine: plain single-site Metropolis, typewriter order."""
    s = [[0] * L for _ in range(L)]
    bJ = J / T
    n = L * L
    e, m = np.empty(sweeps), np.empty(sweeps)
    for t in range(burn + sweeps):
        u = rng.random(n).tolist()
        r = rng.integers(0, q, n).tolist()
        k = 0
        for i in range(L):
            row, up, dn_ = s[i], s[(i - 1) % L], s[(i + 1) % L]
            for j in range(L):
                old, new = row[j], r[k]
                if new != old:
                    nb = (up[j], dn_[j], row[(j - 1) % L], row[(j + 1) % L])
                    d = sum(x == new for x in nb) - sum(x == old for x in nb)
                    if d >= 0 or u[k] < math.exp(bJ * d):
                        row[j] = new
                k += 1
        if t >= burn:
            eq = sum((s[i][j] == s[(i + 1) % L][j]) + (s[i][j] == s[i][(j + 1) % L])
                     for i in range(L) for j in range(L))
            f = max(sum(row.count(c) for row in s) for c in range(q)) / n
            e[t - burn], m[t - burn] = -eq / n, (q * f - 1.0) / (q - 1.0)
    return e, m


def pca_table(rule):
    """Rule code 0..31 = new state of a 0-cell given n=0..4 neighbours equal to 1.
    The 1-cell half is fixed by 0<->1 symmetry: new1(n) = 1 - new0(4 - n)."""
    t0 = [(rule >> n) & 1 for n in range(5)]
    return t0, [1 - t0[4 - n] for n in range(5)]


def rule_text(rule):
    return "".join(str(b) for b in pca_table(rule)[0])


def _pca_obs(s):
    n = s.size
    eq = int((s == np.roll(s, -1, 0)).sum()) + int((s == np.roll(s, -1, 1)).sum())
    return -eq / n, 2.0 * float(s.sum()) / n - 1.0


def sim_pca(L, p, J, burn, sweeps, rng, rule):
    """Synchronous noisy cellular automaton. p = probability each cell is flipped after the rule."""
    t0, t1 = pca_table(rule)
    tab = np.array([t0, t1], dtype=np.int8)
    s = np.ones((L, L), dtype=np.int8)
    e, m = np.empty(sweeps), np.empty(sweeps)
    for t in range(burn + sweeps):
        n = np.roll(s, 1, 0) + np.roll(s, -1, 0) + np.roll(s, 1, 1) + np.roll(s, -1, 1)
        s = tab[s, n] ^ (rng.random((L, L)) < p).astype(np.int8)
        if t >= burn:
            e[t - burn], m[t - burn] = _pca_obs(s)
    return e, m


def sim_pca_ref(L, p, J, burn, sweeps, rng, rule):
    """Reference PCA engine: explicit loops and independently decoded rule bits."""
    # Deliberately do not call pca_table(): this path independently decodes the rule.
    bits = tuple((int(rule) // (2 ** n)) % 2 for n in range(5))
    tab = (bits, tuple(1 - bits[4 - n] for n in range(5)))
    s = [[1] * L for _ in range(L)]
    N = L * L
    e, m = np.empty(sweeps), np.empty(sweeps)
    for t in range(burn + sweeps):
        u = rng.random(N).tolist()
        new = [[0] * L for _ in range(L)]
        k = 0
        for i in range(L):
            for j in range(L):
                n = s[(i - 1) % L][j] + s[(i + 1) % L][j] + s[i][(j - 1) % L] + s[i][(j + 1) % L]
                v = tab[s[i][j]][n]
                new[i][j] = v ^ (1 if u[k] < p else 0)
                k += 1
        s = new
        if t >= burn:
            eq = sum((s[i][j] == s[(i + 1) % L][j]) + (s[i][j] == s[i][(j + 1) % L])
                     for i in range(L) for j in range(L))
            e[t - burn], m[t - burn] = -eq / N, 2.0 * sum(map(sum, s)) / N - 1.0
    return e, m


SIMS = {"fast": sim_fast, "ref": sim_ref, "null_iid": sim_null}
POTTS = {"fast": sim_potts, "ref": sim_potts_ref}
PCA = {"fast": sim_pca, "ref": sim_pca_ref}


def tau_int(x):
    x = np.asarray(x, float) - np.mean(x)
    n = len(x)
    if n < 4 or x.var() == 0:
        return 0.5
    f = np.fft.rfft(x, 2 * n)
    ac = np.fft.irfft(f * np.conj(f))[:n]
    ac /= ac[0]
    s = 0.5
    for k in range(1, n):
        if ac[k] < 0:
            break
        s += ac[k]
    return float(s)


def summarize(e, m, nblocks=10):
    n = len(m) // nblocks * nblocks
    a, m2 = np.abs(m[:n]), m[:n] ** 2

    def blk(x):
        return [float(v) for v in x.reshape(nblocks, -1).mean(axis=1)]

    return {"absm": blk(a), "m2": blk(m2), "m4": blk(m2 ** 2), "e": blk(e[:n])}


def run_spec(spec):
    """Pure function: spec -> result. Seeded only by the spec itself (counter-based RNG)."""
    rng = np.random.Generator(np.random.Philox(key=int(sha(canon(spec))[:32], 16)))
    if spec["sub"] == "pca":
        e, m = PCA[spec["engine"]](spec["L"], spec["T"], spec["J"], spec["burn"], spec["sweeps"], rng, spec["rule"])
    elif spec["sub"] == "potts":
        e, m = POTTS[spec["engine"]](spec["L"], spec["T"], spec["J"], spec["burn"], spec["sweeps"], rng, spec["q"])
    else:
        e, m = SIMS[spec["engine"]](spec["L"], spec["T"], spec["J"], spec["burn"], spec["sweeps"], rng)
    return {"spec": spec, "blocks": summarize(e, m), "tau_absm": round(tau_int(np.abs(m)), 3),
            "n": int(len(m)),
            "prov": {"code": code_hash(), "numpy": np.__version__, "python": platform.python_version()}}


def run_many(specs, parallel):
    if parallel <= 1:
        return [run_spec(s) for s in specs]
    with ProcessPoolExecutor(max_workers=parallel) as ex:
        return list(ex.map(run_spec, specs, chunksize=2))


# -------------------------------------------------------------- analysis
def load_results(log, engine="fast", J=None, sub=None, rule=None):
    sub = sub or M["sub"]
    out = []
    for j in project(log.events).values():
        s = j["spec"]
        if (j["state"] == "done" and s["engine"] == engine and s["sub"] == sub
                and (J is None or s["J"] == J) and (rule is None or s.get("rule") == rule)):
            out.append(log.get_artifact(j["artifact"]))
    return out


def pool_blocks(results):
    g = {}
    for r in results:
        s = r["spec"]
        d = g.setdefault((s["L"], s["T"]), {k: [] for k in ("absm", "m2", "m4", "e")})
        for k in d:
            d[k] += r["blocks"][k]
    return g


def curves(g, rng=None, divT=True):
    """(T, chi, binder, |m|) per size. chi and binder are computed from generic moments."""
    out = {}
    for (L, T), d in sorted(g.items()):
        n = len(d["m2"])
        idx = np.arange(n) if rng is None else rng.integers(0, n, n)
        absm, m2, m4 = (float(np.asarray(d[k])[idx].mean()) for k in ("absm", "m2", "m4"))
        out.setdefault(L, []).append((T, L * L * (m2 - absm ** 2) / (T if divT else 1.0),
                                      1 - m4 / (3 * m2 ** 2), absm))
    return {L: np.array(v) for L, v in out.items()}


def estimate(cv):
    Ls = sorted(cv)
    peaks = {}
    for L in Ls:
        T, chi = cv[L][:, 0], cv[L][:, 1]
        i = int(np.argmax(chi))
        Tp, hp, edge = float(T[i]), float(chi[i]), i in (0, len(T) - 1)
        if not edge:
            c = np.polyfit(T[i - 1:i + 2], chi[i - 1:i + 2], 2)
            if c[0] < 0:
                x = -c[1] / (2 * c[0])
                if T[i - 1] <= x <= T[i + 1]:
                    Tp, hp = float(x), float(np.polyval(c, x))
        peaks[L] = (Tp, hp, edge)
    g_nu = float(np.polyfit(np.log(Ls), np.log([peaks[L][1] for L in Ls]), 1)[0])
    tp = float(np.mean([peaks[L][0] for L in Ls]))
    picked = []
    for L1, L2 in zip(Ls[:-1], Ls[1:]):
        a, b = cv[L1], cv[L2]
        if len(a) == len(b) and np.allclose(a[:, 0], b[:, 0]):
            d, T = a[:, 2] - b[:, 2], a[:, 0]
        else:  # different noise grids per size (zoomed): compare on a fine common grid
            lo, hi = max(a[0, 0], b[0, 0]), min(a[-1, 0], b[-1, 0])
            if lo >= hi:
                continue
            T = np.linspace(lo, hi, 4001)
            d = np.interp(T, a[:, 0], a[:, 2]) - np.interp(T, b[:, 0], b[:, 2])
        cr = [float(T[i] + (T[i + 1] - T[i]) * (-d[i]) / (d[i + 1] - d[i]))
              for i in range(len(d) - 1) if d[i] < 0 <= d[i + 1]]
        if cr:
            picked.append(min(cr, key=lambda x: abs(x - tp)))
    tc = float(np.mean(picked)) if picked else None
    b_nu = None
    if tc is not None:
        am = [float(np.interp(tc, cv[L][:, 0], cv[L][:, 3])) for L in Ls]
        if min(am) > 0:
            b_nu = float(-np.polyfit(np.log(Ls), np.log(am), 1)[0])
    return {"peaks": peaks, "g_nu": g_nu, "tp": tp, "tc": tc, "b_nu": b_nu,
            "edge": any(p[2] for p in peaks.values())}


def resample_run_blocks(results, rng):
    """Hierarchical bootstrap: resample independent runs, then blocks within each run."""
    grouped = {}
    for result in results:
        spec = result["spec"]
        key = (spec["L"], spec["T"])
        grouped.setdefault(key, []).append(result["blocks"])
    out = {}
    for key, runs in grouped.items():
        picked = rng.integers(0, len(runs), len(runs))
        merged = {k: [] for k in ("absm", "m2", "m4", "e")}
        for run_index in picked:
            blocks = runs[int(run_index)]
            n = len(blocks["m2"])
            sample = rng.integers(0, n, n)
            for name in merged:
                values = np.asarray(blocks[name])
                merged[name].extend(float(values[i]) for i in sample)
        out[key] = merged
    return out


def analyze_results(results, B=100, seed=0, divT=True):
    g = pool_blocks(results)
    est = estimate(curves(g, divT=divT))
    rng = np.random.default_rng(seed)
    boots = []
    for _ in range(B):
        try:
            sample = resample_run_blocks(results, rng)
            boots.append(estimate(curves(sample, divT=divT)))
        except (ValueError, np.linalg.LinAlgError):
            pass
    run_counts = {}
    for result in results:
        spec = result["spec"]
        key = (spec["L"], spec["T"])
        run_counts[key] = run_counts.get(key, 0) + 1
    est["independent_runs_min"] = min(run_counts.values(), default=0)
    est["bootstrap_method"] = "hierarchical: runs then within-run blocks"

    def ci(key):
        v = np.array([b[key] for b in boots if b[key] is not None and np.isfinite(b[key])])
        if len(v) < 10:
            return (None, None)
        return (float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5)))

    est["ci"] = {k: ci(k) for k in ("g_nu", "tc", "b_nu", "tp")}
    lo = est["ci"]["g_nu"][0]
    est["detected"] = bool(lo is not None and lo > 0.5 and est["tc"] is not None and not est["edge"])
    return est


def r2_check(log, rule=None):
    ref = pool_blocks(load_results(log, "ref", 1.0, rule=rule))
    fast = pool_blocks(load_results(log, "fast", 1.0, rule=rule))
    rows = []
    for (L, T), d in sorted(ref.items()):
        f = fast.get((L, T))
        if not f:
            continue
        for k in ("absm", "e"):
            a, b = np.array(d[k]), np.array(f[k])
            se = math.sqrt(a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b))
            rows.append((L, T, k, float(a.mean()), float(b.mean()), abs(a.mean() - b.mean()) / max(se, 1e-12)))
    return bool(rows) and all(r[-1] < 5 for r in rows), rows


# ------------------------------------------------------------- selector
def plan(log):
    if M.get("multi"):
        return plan_pca(log)
    jobs = project(log.events)
    if any(j["state"] in ("queued", "leased") and j["attempt"] < MAX_ATTEMPTS for j in jobs.values()):
        return "queue not empty; nothing to plan"
    plans = [e["payload"] for e in log.events if e["type"] == "Plan"]
    stage = max((p["stage"] for p in plans), default=0)
    if stage == 0:
        co = M["coarse"]
        specs = [make_spec(1.0, L, T, s) for L in SIZES for T in co for s in range(3)]
        specs += [make_spec(1.0, 8, T, s, "ref") for T in M["r2"] for s in range(3)]
        reason = (f"stage 1 [{M['label']}]: no data yet -> space-filling coarse sweep "
                  f"T={co[0]}..{co[-1]} (step {round(co[1] - co[0], 4)}), "
                  "3 sizes x 3 seeds, plus reference-engine jobs (L=8) for the R2 check")
        temps = []
    else:
        est = analyze_results(load_results(log, "fast", 1.0), B=60)
        last = [p for p in plans if p["stage"] == stage][-1]
        if stage == 1:
            tp = est["tp"]
            temps = [round(float(t), 4) for t in tp + np.linspace(-M["span"], M["span"], 11)]
            specs = [make_spec(1.0, L, T, s) for L in SIZES for T in temps for s in range(3)]
            reason = (f"stage 2 [{M['label']}]: susceptibility-like peak sits near T={tp:.3f} on the coarse grid "
                      f"-> refine +-{M['span']} around it (11 points) to resolve the peak and the crossings")
        else:
            lo, hi = est["ci"]["g_nu"]
            nseed = last["seed_max"] + 1
            if lo is None or (hi - lo) <= 0.35 or nseed >= 9:
                return (f"converged enough for V0 (CI width of exponent = "
                        f"{'n/a' if lo is None else round(hi - lo, 3)}, seeds={nseed}); nothing to add")
            temps = last["temps"]
            specs = [make_spec(1.0, L, T, s) for L in SIZES for T in temps for s in range(nseed, nseed + 3)]
            reason = (f"stage {stage + 1}: exponent CI width {hi - lo:.2f} > 0.35 -> 3 more seeds "
                      f"at the refined temperatures to cut statistical error")
    stage_new = stage + 1
    n = enqueue(log, specs)
    seed_max = max(s["seed"] for s in specs)
    log.append("Plan", {"stage": stage_new, "reason": reason, "n_jobs": n, "temps": temps,
                         "seed_max": seed_max})
    return f"{reason} [{n} jobs enqueued]"


def top_window(Ls):
    return tuple(sorted(set(Ls))[-3:])


def restrict(results, sizes):
    """Keep the given sizes, and only the noise levels present for every one of them."""
    res = [x for x in results if x["spec"]["L"] in sizes]
    common = None
    for L in sizes:
        Ts = {x["spec"]["T"] for x in res if x["spec"]["L"] == L}
        common = Ts if common is None else common & Ts
    return [x for x in res if x["spec"]["T"] in (common or set())]


def pca_estimates(log, rules, B, sizes=None):
    """sizes=None: sizes up to 32 (screening/refinement); 'top': the three largest sizes with data;
    or an explicit tuple of sizes."""
    out = {}
    for r in rules:
        res = load_results(log, "fast", 1.0, rule=r)
        Ls = {x["spec"]["L"] for x in res}
        if sizes is None:
            use = tuple(sorted(L for L in Ls if L in SIZES))
        elif sizes == "top":
            use = top_window(Ls)
        else:
            use = tuple(sizes)
        if len(use) < 2 or not set(use) <= Ls:
            continue
        try:
            out[r] = analyze_results([x for x in res if x["spec"]["L"] in use], B=B, divT=False)
            out[r]["sizes"] = use
        except (ValueError, np.linalg.LinAlgError):
            out[r] = None  # degenerate data (e.g. constant order parameter)
    return out


def zoom_specs(log, flagged):
    """The susceptibility peak narrows like 1/L, so a fixed noise grid stops resolving it at large sizes.
    For every candidate rule and size >= 32, put a finer grid around the current peak until the spacing
    is a fraction of the estimated peak width."""
    specs, notes = [], []
    for r in flagged:
        res = load_results(log, "fast", 1.0, rule=r)
        Ls = sorted({x["spec"]["L"] for x in res})
        win = top_window(Ls)
        sub = [x for x in res if x["spec"]["L"] in win]
        try:
            est0 = estimate(curves(pool_blocks(sub), divT=False))
        except (ValueError, np.linalg.LinAlgError):
            continue
        pc = est0["tc"] if est0["tc"] is not None else est0["tp"]
        cv = curves(pool_blocks(res), divT=False)
        for L in sorted(cv):
            if L < 32:
                continue
            a = cv[L]
            T, chi = a[:, 0], a[:, 1]
            i = int(np.argmax(chi))
            gaps = [T[i] - T[i - 1]] if i > 0 else []
            gaps += [T[i + 1] - T[i]] if i < len(T) - 1 else []
            spacing = float(max(gaps))
            target = 4.7 * pc / L / 4.0  # peak width ~ 4.7*pc/L; want >= 4 points across it
            if spacing <= target * 1.15:
                continue
            lo, hi = min(T[i], pc) - spacing, max(T[i], pc) + spacing
            grid = [round(float(x), 4) for x in np.linspace(max(lo, 0.001), min(hi, 0.5), 13)]
            specs += [make_spec(1.0, L, p, s, rule=r) for p in grid for s in range(3)]
            notes.append(f"rule {r} L={L}: peak at p={T[i]:.4f}, grid spacing {spacing:.4f} > {target:.4f}")
    return specs, notes


def replication_specs(log, flagged, extra_seeds=5):
    """Add independent runs near each candidate's susceptibility peak at the three largest sizes."""
    specs, notes = [], []
    for r in flagged:
        res = load_results(log, "fast", 1.0, rule=r)
        sizes = top_window(x["spec"]["L"] for x in res)
        cv = curves(pool_blocks(res), divT=False)
        for L in sizes:
            if L not in cv:
                continue
            arr = cv[L]
            temps = arr[:, 0]
            peak = int(np.argmax(arr[:, 1]))
            chosen = range(max(0, peak - 4), min(len(temps), peak + 5))
            for i in chosen:
                T = float(temps[i])
                matching = [x["spec"]["seed"] for x in res
                            if x["spec"]["L"] == L and abs(x["spec"]["T"] - T) < 1e-10]
                first_seed = max(matching, default=-1) + 1
                for seed in range(first_seed, first_seed + extra_seeds):
                    specs.append(make_spec(1.0, L, T, seed, rule=r))
            notes.append(f"rule {r} L={L}: {extra_seeds} additional seeds near p={temps[peak]:.5f}")
    return specs, notes


def plan_pca(log):
    """Selector for the rule-family mission: screen every rule, spend effort only where a transition
    candidate appears, then test whether odd-looking exponents survive much larger systems."""
    jobs = project(log.events)
    if any(j["state"] in ("queued", "leased") and j["attempt"] < MAX_ATTEMPTS for j in jobs.values()):
        return "queue not empty; nothing to plan"
    plans = [e["payload"] for e in log.events if e["type"] == "Plan"]
    stage = max((p["stage"] for p in plans), default=0)
    co, span = M["coarse"], M["span"]
    flagged, temps, seed_max, big_seed_max, zoom_round, replication_round = [], {}, 1, -1, 0, 0
    if stage == 0:
        specs = [make_spec(1.0, L, p, s, rule=r) for r in RULES for L in SIZES for p in co for s in range(2)]
        reason = (f"stage 1 [{M['label']}]: no data yet -> screen all {len(RULES)} rules on a coarse noise grid "
                  f"p={co[0]}..{co[-1]} (step {round(co[1] - co[0], 4)}), 3 sizes x 2 seeds each")
    else:
        last = [p for p in plans if p["stage"] == stage][-1]
        if stage == 1:
            est = pca_estimates(log, RULES, B=40)
            flagged = sorted(r for r, e in est.items() if e and e["detected"])
            if not flagged:
                log.append("Plan", {"stage": 2, "reason": "stage 2: no rule passed screening -> nothing to refine",
                                    "n_jobs": 0, "flagged": [], "temps": {}, "seed_max": 1, "big_seed_max": -1})
                return "no rule passed screening"
            for r in flagged:
                tp = est[r]["tp"]
                temps[str(r)] = [round(min(0.5, max(0.005, float(x))), 4) for x in tp + np.linspace(-span, span, 11)]
            specs = [make_spec(1.0, L, p, s, rule=r) for r in flagged for L in SIZES for p in temps[str(r)] for s in range(3)]
            specs += [make_spec(1.0, 8, temps[str(r)][i], s, "ref", rule=r) for r in flagged for i in (0, 5, 10) for s in range(3)]
            seed_max = 2
            reason = (f"stage 2 [{M['label']}]: {len(flagged)} of {len(RULES)} rules show a transition signal "
                      f"(rules {flagged}) -> refine +-{span} around each susceptibility peak and add reference-engine "
                      f"jobs (R2); the other rules get no more compute")
        else:
            flagged, temps, seed_max = last["flagged"], last["temps"], last["seed_max"]
            big_seed_max = last.get("big_seed_max", -1)
            zoom_round = last.get("zoom_round", 0)
            if not flagged:
                return "converged: no candidate rules"
            if big_seed_max < 0:
                specs = [make_spec(1.0, L, p, s, rule=r) for r in flagged for L in BIG_SIZES
                         for p in temps[str(r)] for s in range(3)]
                big_seed_max = 2
                reason = (f"stage {stage + 1} [{M['label']}]: finite-size check -> run candidate rules {flagged} at much "
                          f"larger sizes L={list(BIG_SIZES)} (same noise levels, 3 seeds) to see whether odd exponents "
                          f"are only small-system effects")
            else:
                zr = max((p.get("zoom_round", 0) for p in plans), default=0)
                specs, notes = zoom_specs(log, flagged) if zr < 3 else ([], [])
                if specs:
                    zoom_round = zr + 1
                    reason = (f"stage {stage + 1} [{M['label']}]: zoom round {zoom_round} -> the peak is narrower than the "
                              f"noise grid at large sizes ({len(notes)} rule/size pairs, e.g. {notes[0]}); "
                              f"finer grid around each peak")
                else:
                    estimates = pca_estimates(log, flagged, B=100, sizes="top")
                    unresolved = []
                    for rule, estimate_result in estimates.items():
                        if estimate_result is None:
                            unresolved.append(rule)
                            continue
                        (gl, gh) = estimate_result["ci"]["g_nu"]
                        (bl, bh) = estimate_result["ci"]["b_nu"]
                        if None in (gl, gh, bl, bh) or (gh - gl) > 0.5 or (bh - bl) > 0.4:
                            unresolved.append(rule)
                    replication_round = max((p.get("replication_round", 0) for p in plans), default=0)
                    if not unresolved or replication_round >= 4:
                        return (f"replication stopped: unresolved rules={unresolved}; "
                                f"campaigns={replication_round}; remaining cases stay inconclusive")
                    specs, notes = replication_specs(log, unresolved, extra_seeds=5)
                    if not specs:
                        return f"no eligible replication jobs; remaining cases stay inconclusive"
                    replication_round += 1
                    zoom_round = zr
                    reason = (f"stage {stage + 1} [{M['label']}]: replication campaign {replication_round}/4 -> "
                              f"add 5 independent seeds near peaks for unresolved rules {unresolved} "
                              f"at the three largest sizes ({len(specs)} jobs; {notes[0]})")
    n = enqueue(log, specs)
    log.append("Plan", {"stage": stage + 1, "reason": reason, "n_jobs": n, "flagged": flagged,
                         "temps": temps, "seed_max": seed_max, "big_seed_max": big_seed_max,
                         "zoom_round": zoom_round, "replication_round": replication_round})
    return f"{reason} [{n} jobs enqueued]"


def ci_contains_ising(est):
    """At large sizes the point estimates are noisy, so judge by whether the 95% interval covers Ising."""
    (gl, gh), (bl, bh) = est["ci"]["g_nu"], est["ci"]["b_nu"]
    if None in (gl, gh, bl, bh):
        return None
    return gl <= 1.75 <= gh and bl <= 0.125 <= bh


def classify_ising(est):
    if est is None:
        return "วิเคราะห์ไม่ได้ (ข้อมูลเสื่อม)"
    if not est["detected"]:
        return "ไม่พบจุดเปลี่ยน"
    if max(est.get("sizes", (0,))) > 32:  # large-size data: interval-based judgement
        c = ci_contains_ising(est)
        if c is None:
            return "พบสัญญาณ แต่ข้อมูลยังไม่พอจัดกลุ่ม"
        (gl, gh), (bl, bh) = est["ci"]["g_nu"], est["ci"]["b_nu"]
        if (gh - gl) > 0.5 or (bh - bl) > 0.4:
            return "ยังสรุปไม่ได้: ช่วงความไม่แน่นอนกว้างเกินไป"
        return "ไม่ขัดแย้งกับ Ising (ที่ขนาดใหญ่)" if c else "ไม่เข้ากับ Ising class: ผู้สมัครที่ต้องตรวจเพิ่ม"
    lo, hi = est["ci"]["g_nu"]
    if lo is None or hi - lo > 1.2:
        return "พบสัญญาณ แต่ข้อมูลยังไม่พอจัดกลุ่ม"
    gok = abs(est["g_nu"] - 1.75) < 0.3
    bok = est["b_nu"] is not None and abs(est["b_nu"] - 0.125) < 0.07
    if gok and bok:
        return "เข้ากับ Ising class"
    if gok:
        return "ใกล้ Ising (γ/ν ตรง, β/ν ต่างเล็กน้อย)"
    return "ไม่เข้ากับ Ising class: ผู้สมัครที่ต้องตรวจเพิ่ม"


# ---------------------------------------------------------------- report
def fmt(x, nd=3):
    return "n/a" if x is None else f"{x:.{nd}f}"


def write_report(log):
    if M.get("multi"):
        return write_report_pca(log)
    jobs = project(log.events)
    states = {}
    for j in jobs.values():
        states[j["state"]] = states.get(j["state"], 0) + 1
    ok, n = verify_chain(log.events)
    ktc, kg, kb = M["known"]
    lines = [f"# รายงาน Discovery Engine V0 — {M['label']}",
             "",
             f"สร้างเมื่อ {time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime())} UTC · code `{code_hash()}`",
             "",
             "ผลทั้งหมดนี้เป็นผลของ simulation ภายใต้ model และ assumption ด้านล่าง ไม่ใช่กฎของธรรมชาติ",
             "",
             "## สถานะ",
             f"- events {n} รายการ · hash chain: {'ผ่าน' if ok else 'ไม่ผ่าน'}",
             f"- jobs: " + ", ".join(f"{k} {v}" for k, v in sorted(states.items())),
             ""]
    results = load_results(log, "fast", 1.0)
    if len({r["spec"]["L"] for r in results}) < 2:
        lines += ["ยังมีข้อมูลไม่พอสำหรับวิเคราะห์ (ต้องรัน plan และ work ก่อน)"]
    else:
        est = analyze_results(results)
        r2ok, rows = r2_check(log)
        ci = est["ci"]
        lines += [f"## ผลการประมาณ (substrate: {M['label']}, ขนาด L = "
                  + ", ".join(str(L) for L in sorted(est["peaks"])) + ")",
                  "",
                  "| ปริมาณ | ค่าประมาณ | 95% CI (bootstrap) |",
                  "|---|---|---|",
                  f"| T ที่ susceptibility สูงสุด (เฉลี่ยทุกขนาด) | {fmt(est['tp'])} | {fmt(ci['tp'][0])} ถึง {fmt(ci['tp'][1])} |",
                  f"| T ที่เส้น Binder ตัดกัน | {fmt(est['tc'])} | {fmt(ci['tc'][0])} ถึง {fmt(ci['tc'][1])} |",
                  f"| เลขชี้กำลังของยอด susceptibility เทียบ L | {fmt(est['g_nu'])} | {fmt(ci['g_nu'][0])} ถึง {fmt(ci['g_nu'][1])} |",
                  f"| เลขชี้กำลังของ order statistic ที่จุดตัด | {fmt(est['b_nu'])} | {fmt(ci['b_nu'][0])} ถึง {fmt(ci['b_nu'][1])} |",
                  "",
                  "## คำตัดสิน"]
        if est["detected"]:
            level = "L2 (ชั่วคราว)" if r2ok else "L1"
            lines += [f"พบ candidate ของ phase transition ระดับ **{level}**: ยอด susceptibility สูงขึ้นตามขนาดระบบ "
                      "(CI ล่างของเลขชี้กำลัง > 0.5) และเส้น Binder ตัดกัน",
                      "",
                      "L2 ต้องผ่าน R2 และมี ≥ 3 ขนาด; R2 ที่นี่เขียนโดยผู้เขียนเดียวกัน ไม่ใช่ clean-room (R3) "
                      "จึงเป็น L2 แบบชั่วคราว ยังไม่มีสิทธิ์ขึ้น L3"]
        else:
            lines += ["ยังไม่พบสัญญาณที่ผ่านเกณฑ์ (ไม่ถือว่าพิสูจน์ว่าไม่มี)"]
        lines += ["", "## R2: reference engine เทียบ fast engine (L=8)",
                  f"ผล: {'ผ่าน' if r2ok else 'ไม่ผ่านหรือยังไม่มีข้อมูล'} (เกณฑ์ |z| < 5)", "",
                  "| L | T | observable | ref | fast | z |", "|---|---|---|---|---|---|"]
        lines += [f"| {L} | {T} | {k} | {a:.4f} | {b:.4f} | {z:.2f} |" for L, T, k, a, b, z in rows]
        lines += ["", "## Assumption ledger",
                  f"- กฎ: Metropolis บน {M['label']}, J=1, boundary แบบ periodic, เริ่มจากสถานะเรียงตัวทั้งหมด",
                  "- ขนาด L = 8, 16, 32 เท่านั้น (finite-size effects ยังมีผล)",
                  "- ตารางอุณหภูมิถูกเลือกโดย selector ตามเหตุผลในหัวข้อถัดไป",
                  "- analysis ไม่ได้รับค่าที่รู้ล่วงหน้าใด ๆ; ใช้ moment ทั่วไปของสถานะ (ค่าเฉลี่ย |m|, m², m⁴)",
                  "", "## เทียบความรู้เดิม (ทำหลังวิเคราะห์ ระบบไม่ได้ถูกบอกค่าเหล่านี้)",
                  f"- ค่า exact ของ {M['label']}: Tc = {ktc:.4f}, γ/ν = {kg:.4f}, β/ν = {kb:.4f}",
                  f"- ความต่างจากค่าประมาณ: Tc {fmt(None if est['tc'] is None else est['tc'] - ktc)}, "
                  f"γ/ν {fmt(est['g_nu'] - kg)}, β/ν {fmt(None if est['b_nu'] is None else est['b_nu'] - kb)}"]
    plans = [e["payload"] for e in log.events if e["type"] == "Plan"]
    if plans:
        lines += ["", "## ประวัติการเลือกการทดลอง"]
        lines += [f"- {p['reason']} ({p['n_jobs']} jobs)" for p in plans]
    with open(REPORT, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    return REPORT


def ising_distance_ok(e):
    return (e is not None and e["b_nu"] is not None
            and abs(e["g_nu"] - 1.75) < 0.3 and abs(e["b_nu"] - 0.125) < 0.07)


def trend_verdict(wins):
    """wins: list of (sizes, estimate) from small to large windows."""
    last = wins[-1][1]
    if last is None or not last["detected"]:
        return "สัญญาณจุดเปลี่ยนหายไปเมื่อระบบใหญ่ขึ้น"
    c = ci_contains_ising(last)
    if c is None:
        return "ที่ขนาดใหญ่สุดข้อมูลยังไม่พอจะสรุป"
    (gl, gh), (bl, bh) = last["ci"]["g_nu"], last["ci"]["b_nu"]
    wide = (gh - gl > 0.5) or (bh - bl > 0.4)
    if wide:
        return "ยังสรุปไม่ได้: ช่วงความไม่แน่นอนกว้างเกินไป"
    if c:
        return "ไม่ขัดแย้งกับ Ising ที่ขนาดใหญ่สุด"
    return "ช่วงความไม่แน่นอนไม่ครอบค่า Ising ที่ขนาดใหญ่สุด: ผู้สมัครที่ควรให้ผู้เชี่ยวชาญตรวจ"


def is_inconclusive_classification(label):
    return any(token in label for token in ("ยังสรุปไม่ได้", "ข้อมูลยังไม่พอ", "รอการซูม"))


def write_report_pca(log):
    jobs = project(log.events)
    states = {}
    for j in jobs.values():
        states[j["state"]] = states.get(j["state"], 0) + 1
    ok, n = verify_chain(log.events)
    plans = [e["payload"] for e in log.events if e["type"] == "Plan"]
    lines = [f"# รายงาน Discovery Engine — {M['label']}", "",
             f"สร้างเมื่อ {time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime())} UTC · code `{code_hash()}`", "",
             "ผลทั้งหมดนี้เป็นผลของ simulation ภายใต้ model และ assumption ด้านล่าง ไม่ใช่กฎของธรรมชาติ", "",
             "## สถานะ",
             f"- events {n} รายการ · hash chain: {'ผ่าน' if ok else 'ไม่ผ่าน'}",
             "- jobs: " + ", ".join(f"{k} {v}" for k, v in sorted(states.items())), ""]
    est = pca_estimates(log, RULES, B=60, sizes="top")
    stage = max((p["stage"] for p in plans), default=0)
    pending = any(j["state"] in ("queued", "leased") and j["attempt"] < MAX_ATTEMPTS for j in jobs.values())
    final = stage >= 2 and not pending  # coarse-grid exponents are biased low; only classify after refinement
    rows, counts = [], {}
    f3 = lambda x: "-" if x is None else f"{x:.3f}"
    for r in RULES:
        if r not in est:
            continue
        e = est[r]
        cls = classify_ising(e) if (final or not (e and e["detected"])) else "พบสัญญาณ รอการซูมเพิ่ม"
        r2ok, _ = r2_check(log, r)
        validated = bool(e and e["detected"] and not is_inconclusive_classification(cls))
        lvl = ("L2 ชั่วคราว" if r2ok else "L1") if validated else "-"
        counts[cls] = counts.get(cls, 0) + 1
        win = "/".join(str(L) for L in e["sizes"]) if e else "-"
        rows.append(f"| {r} | {rule_text(r)} | {f3(e and e['tc'])} | {f3(e and e['g_nu'])} | "
                    f"{f3(e and e['b_nu'])} | {win} | {lvl} | {cls} |")
    lines += ["## สรุปแบบง่าย",
              f"ระบบลองกฎ {len(est)} แบบ (กฎที่สมมาตรเมื่อสลับ 0 กับ 1) แล้วตรวจว่ากฎไหนมีจุดเปลี่ยนสถานะเมื่อเพิ่มสัญญาณรบกวน:"]
    lines += [f"- {c}: {k} กฎ" for c, k in sorted(counts.items(), key=lambda x: -x[1])]
    min_runs = min((e.get("independent_runs_min", 0) for e in est.values() if e), default=0)
    lines += [f"- 95% CI: hierarchical bootstrap (run → blocks); independent runs ต่ำสุดต่อ (L,T) = {min_runs}"]

    # finite-size check for the candidates that have data at large sizes
    verdicts = []
    for r in RULES:
        res = load_results(log, "fast", 1.0, rule=r)
        Ls = sorted({x["spec"]["L"] for x in res})
        if len(Ls) < 4 or max(Ls) <= 32:
            continue
        wins = []
        for i in range(len(Ls) - 2):
            w = tuple(Ls[i:i + 3])
            try:
                ew = analyze_results([x for x in res if x["spec"]["L"] in w], B=60, divT=False)
            except (ValueError, np.linalg.LinAlgError):
                ew = None
            wins.append((w, ew))
        verdicts.append((r, wins, trend_verdict(wins)))
    if verdicts:
        lines += ["", "## ตรวจด้วยระบบขนาดใหญ่ขึ้น (ขนาด L เล็กไปใหญ่)",
                  "เทียบค่าที่ได้เมื่อใช้ระบบขนาดต่างกัน ถ้าค่าขยับเข้าหา Ising (γ/ν = 1.75, β/ν = 0.125) "
                  "เมื่อระบบใหญ่ขึ้น แปลว่าความแปลกมาจากระบบเล็ก ที่ขนาดใหญ่ค่าจุดแกว่งมาก จึงตัดสินด้วย "
                  "\"ช่วงความไม่แน่นอน 95% ครอบค่า Ising หรือไม่\"", ""]
        for r, wins, v in verdicts:
            lines += [f"**กฎ {r}** ({rule_text(r)}): {v}", "",
                      "| ขนาดที่ใช้ | p_c | γ/ν | β/ν |", "|---|---|---|---|"]
            lines += [f"| {'/'.join(map(str, w))} | {f3(e and e['tc'])} | {f3(e and e['g_nu'])} | {f3(e and e['b_nu'])} |"
                      for w, e in wins]
            lines += [""]
    lines += ["", "ตารางหลัก: รหัสกฎ · ตารางกฎ (เมื่อเซลล์เป็น 0 และเพื่อนบ้านเป็น 1 จำนวน 0..4 ตัว จะเปลี่ยนเป็นอะไร) · "
              "สัญญาณรบกวน p ที่จุดเปลี่ยน · γ/ν · β/ν · ขนาดที่ใช้ (3 ขนาดใหญ่สุดที่มีข้อมูล) · ระดับ · การจัดกลุ่ม", "",
              "| กฎ | ตาราง | p_c | γ/ν | β/ν | ขนาด | ระดับ | จัดกลุ่ม |", "|---|---|---|---|---|---|---|---|"]
    lines += rows
    lines += ["", "## ข้อควรรู้",
              "- การจัดกลุ่มเทียบกับ Ising เท่านั้น (γ/ν = 1.75, β/ν = 0.125) ที่ขนาด ≤ 32 ใช้เกณฑ์ |ต่าง| < 0.3 และ < 0.07 "
              "ที่ขนาดใหญ่กว่านั้นใช้ช่วงความไม่แน่นอน 95%",
              "- เท่าที่ผมทราบ กฎที่สมมาตรแบบนี้คาดว่าจะอยู่ใน Ising class (ข้อเสนอของ Grinstein และคณะ ปี 1985) "
              "ดังนั้นผลที่เข้ากับ Ising คือการค้นพบซ้ำของสิ่งที่รู้แล้ว ไม่ใช่ของใหม่",
              "- ผู้สมัครที่ \"ไม่เข้ากับ Ising\" ยังไม่ใช่การค้นพบ: อาจเกิดจากขนาดระบบ ข้อมูลไม่พอ "
              "หรือลำดับแบบสลับที่ observable ชุดนี้วัดไม่ได้ ต้องให้มนุษย์ดู",
              "- กฎที่ \"ไม่พบจุดเปลี่ยน\" หมายถึงไม่พบด้วย observable ชุดนี้ ไม่ได้พิสูจน์ว่าไม่มี",
              "- 95% CI ใช้ hierarchical bootstrap: สุ่มการจำลองอิสระก่อน แล้วสุ่มบล็อกภายในแต่ละการจำลอง; จำนวน run ต่ำสุดต่อ (L,T) แสดงในผลวิเคราะห์",
              "- R2 (engine ที่สอง) ทำเฉพาะกฎที่ผ่านการคัดกรอง ที่ L=8", "",
              "## ประวัติการเลือกการทดลอง"]
    lines += [f"- {p['reason']} ({p['n_jobs']} jobs)" for p in plans]
    with open(REPORT, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    return REPORT


# -------------------------------------------------------------- selftest
def selftest(quick):
    parallel = os.cpu_count() or 1
    use_mission("ising")
    tmp = tempfile.mkdtemp(prefix="de-selftest-")
    results = []

    def check(name, ok, detail=""):
        results.append(ok)
        print(f"[{'PASS' if ok else 'FAIL'}] {name}  {detail}", flush=True)

    # 1. hash chain detects tampering
    lg = Log(os.path.join(tmp, "chain"))
    for i in range(5):
        lg.append("Note", {"i": i})
    ok1, _ = verify_chain(lg.events)
    lg.events[2]["payload"]["i"] = 99
    ok2, at = verify_chain(lg.events)
    check("hash chain: valid log passes, tampered log fails", ok1 and not ok2, f"(tamper caught at seq {at})")

    # 2. hierarchical bootstrap preserves run clusters and block counts
    synthetic = []
    for seed_value, offset in ((0, 0.0), (1, 100.0)):
        blocks = {k: [offset + i for i in range(10)] for k in ("absm", "m2", "m4", "e")}
        synthetic.append({"spec": {"L": 8, "T": 2.3, "seed": seed_value}, "blocks": blocks})
    sampled = resample_run_blocks(synthetic, np.random.default_rng(7))
    values = sampled[(8, 2.3)]["e"]
    check("hierarchical bootstrap: resamples run clusters and retains block count",
          len(values) == 20 and len(set(values)) >= 2)

    # 3. determinism
    spec = make_spec(1.0, 8, 2.3, 0)
    spec.update(burn=50, sweeps=400)
    check("determinism: same spec -> identical result", canon(run_spec(spec)) == canon(run_spec(spec)))

    # 3. crash / resume
    cdir = os.path.join(tmp, "crash")
    lg = Log(cdir)
    specs = []
    for T in COARSE:
        for s in range(2):
            sp = make_spec(1.0, 8, T, s)
            sp.update(burn=100, sweeps=1500)
            specs.append(sp)
    enqueue(lg, specs)
    env = dict(os.environ, DE_STATE=cdir)
    proc = subprocess.Popen([sys.executable, os.path.abspath(__file__), "work", "--parallel", "1",
                             "--budget-seconds", "600"], env=env, stdout=subprocess.DEVNULL)
    t0 = time.time()
    while time.time() - t0 < 60:
        time.sleep(0.2)
        with open(os.path.join(cdir, "events.jsonl"), "rb") as f:
            if f.read().count(b'"JobCompleted"') >= 3:
                break
    proc.kill()  # SIGKILL: no cleanup of any kind
    proc.wait()
    lg = Log(cdir)
    before = sum(1 for j in project(lg.events).values() if j["state"] == "done")
    work(lg, 600, parallel, reclaim=True, owner="resumed")
    lg = Log(cdir)
    jobs = project(lg.events)
    completes = [e["payload"]["job_id"] for e in lg.events if e["type"] == "JobCompleted"]
    ok_chain, _ = verify_chain(lg.events)
    check("crash/resume: kill -9 mid-run, rerun finishes every job exactly once",
          all(j["state"] == "done" for j in jobs.values()) and len(completes) == len(set(completes)) == len(specs)
          and ok_chain and not verify_artifacts(lg),
          f"(done before kill: {before}/{len(specs)})")

    # 4. second engine agreement (R2)
    rdir = Log(os.path.join(tmp, "r2"))
    r2specs = []
    for T in (1.8, 2.3, 3.0):
        for s in range(3):
            for eng in ("fast", "ref"):
                sp = make_spec(1.0, 8, T, s, eng)
                if quick:
                    sp.update(burn=100, sweeps=2000)
                r2specs.append(sp)
    enqueue(rdir, r2specs)
    work(rdir, 3600, parallel, reclaim=False)
    ok, rows = r2_check(rdir)
    check("R2: reference engine and fast engine agree (|z| < 5)", ok,
          f"(max |z| = {max(r[-1] for r in rows):.2f} over {len(rows)} comparisons)")

    # 5. null battery: no transition exists, pipeline must not claim one
    R = 8 if quick else 20
    fp = 0
    for r in range(R):
        sp = [dict(make_spec(1.0, L, T, r, "null_iid"), burn=0, sweeps=2000) for L in SIZES for T in COARSE]
        fp += analyze_results(run_many(sp, 1), B=60, seed=r)["detected"]
    check("null battery: false-positive rate <= 10%", fp / R <= 0.10, f"({fp}/{R} false detections)")

    # 6. planted law: same physics, coupling J=1.5 -> transition must move to 1.5 x Onsager
    grid = [round(2.0 + 0.05 * k, 4) for k in range(13)]
    sweepscale = 0.5 if quick else 1.0

    def sweep_specs(J, seeds):
        out = []
        for L in SIZES:
            for T in grid:
                for s in range(seeds):
                    sp = make_spec(J, L, round(J * T, 4), s)
                    sp["sweeps"] = int(sp["sweeps"] * sweepscale)
                    out.append(sp)
        return out

    est = analyze_results(run_many(sweep_specs(1.5, 2), parallel), B=100)
    target = 1.5 * ONSAGER_TC
    check("planted law (J=1.5): detected, transition found at 1.5 x known value",
          est["detected"] and est["tc"] is not None and abs(est["tc"] - target) < 0.12,
          f"(found {fmt(est['tc'])}, expected {target:.3f})")

    # 7. known answer: rediscover Ising numbers without being told them
    est = analyze_results(run_many(sweep_specs(1.0, 3), parallel), B=100)
    ok = (est["detected"] and abs(est["tc"] - ONSAGER_TC) < 0.06 and abs(est["g_nu"] - 1.75) < 0.3
          and est["b_nu"] is not None and abs(est["b_nu"] - 0.125) < 0.07)
    check("known answer: Tc, gamma/nu, beta/nu close to exact values", ok,
          f"(Tc {fmt(est['tc'])} vs {ONSAGER_TC:.3f}; g/nu {fmt(est['g_nu'])} vs 1.75; b/nu {fmt(est['b_nu'])} vs 0.125)")

    # 8. held-out substrate: Potts q=3 was never used to tune anything
    use_mission("potts3")
    kt, kg, kb = M["known"]
    pgrid = [round(0.85 + 0.025 * k, 4) for k in range(13)]
    psp = []
    for L in SIZES:
        for T in pgrid:
            for sd in range(3):
                sp = make_spec(1.0, L, T, sd)
                sp["sweeps"] = int(sp["sweeps"] * sweepscale)
                psp.append(sp)
    est = analyze_results(run_many(psp, parallel), B=100)
    ok = (est["detected"] and abs(est["tc"] - kt) < 0.04 and abs(est["g_nu"] - kg) < 0.3
          and est["b_nu"] is not None and abs(est["b_nu"] - kb) < 0.07)
    check("held-out substrate Potts q=3: Tc, gamma/nu, beta/nu close to exact values", ok,
          f"(Tc {fmt(est['tc'])} vs {kt:.3f}; g/nu {fmt(est['g_nu'])} vs {kg:.3f}; b/nu {fmt(est['b_nu'])} vs {kb:.3f})")
    # 9. PCA reference validation: independent rule decoding, candidates and controls.
    use_mission("pca")
    table_ok = all(
        tuple((r // (2 ** n)) % 2 for n in range(5)) == tuple(pca_table(r)[0])
        and tuple(1 - ((r // (2 ** (4 - n))) % 2) for n in range(5)) == tuple(pca_table(r)[1])
        for r in RULES
    )
    check("PCA reference rule decoder: all 32 rules match the formal symmetry definition", table_ok)
    exact_rows = []
    for rule in RULES:
        for L, p in ((8, 0.07), (8, 0.19), (16, 0.11)):
            a = sim_pca(L, p, 1.0, 12, 40, np.random.Generator(np.random.Philox(12345)), rule)
            b = sim_pca_ref(L, p, 1.0, 12, 40, np.random.Generator(np.random.Philox(12345)), rule)
            exact_rows.append(all(np.array_equal(x, y) for x, y in zip(a, b)))
    check("PCA reference trajectory: exact fast/reference equality for all 32 rules at multiple sizes/noise levels",
          all(exact_rows), f"({sum(exact_rows)}/{len(exact_rows)} exact comparisons)")
    r2log = Log(os.path.join(tmp, "pca_r2"))
    sp = []
    validation_rules = (7, 8, 23, 24, 0, 31)
    validation_sizes = (8, 16)
    for rule in validation_rules:
        for L in validation_sizes:
            for p in (0.10, 0.15, 0.25):
                for sd in range(3):
                    for eng in ("fast", "ref"):
                        x = make_spec(1.0, L, p, sd, eng, rule=rule)
                        if quick:
                            x.update(burn=80, sweeps=600)
                        sp.append(x)
    enqueue(r2log, sp)
    work(r2log, 3600, parallel, reclaim=False)
    r2_results = {rule: r2_check(r2log, rule) for rule in validation_rules}
    r2_ok = all(ok and rows for ok, rows in r2_results.values())
    worst = max((row[-1] for _, rows in r2_results.values() for row in rows), default=float("inf"))
    check("PCA R2: fast/reference agreement for 4 candidates + 2 controls at L=8,16 (|z| < 5)",
          r2_ok, f"(max |z| = {worst:.2f}; rules={list(validation_rules)})")
    broad_candidate = {"detected": True, "sizes": (32, 64, 128),
                       "ci": {"g_nu": (1.0, 2.5), "b_nu": (-0.1, 0.8)}}
    check("classification: broad intervals remain inconclusive, not Ising-compatible",
          classify_ising(broad_candidate) == "ยังสรุปไม่ได้: ช่วงความไม่แน่นอนกว้างเกินไป")
    check("PCA report verdict: broad intervals remain inconclusive",
          trend_verdict([( (32, 64, 128), broad_candidate )]) == "ยังสรุปไม่ได้: ช่วงความไม่แน่นอนกว้างเกินไป")
    check("PCA validation level: all inconclusive labels suppress L1/L2",
          all(is_inconclusive_classification(label) for label in (
              "ยังสรุปไม่ได้: ช่วงความไม่แน่นอนกว้างเกินไป",
              "พบสัญญาณ แต่ข้อมูลยังไม่พอจัดกลุ่ม",
              "พบสัญญาณ รอการซูมเพิ่ม"))
          and not is_inconclusive_classification("ไม่ขัดแย้งกับ Ising ที่ขนาดใหญ่สุด"))

    # 10. controls: rules with no possible ordering must not be flagged, the majority rule must
    det = {}
    for rule in (0, 31, 24):
        sp = [make_spec(1.0, L, p, sd, rule=rule) for L in SIZES for p in M["coarse"] for sd in range(2)]
        if quick:
            for x in sp:
                x["sweeps"] = x["sweeps"] // 2
        det[rule] = analyze_results(run_many(sp, parallel), B=60, divT=False)["detected"]
    check("rule family controls: frozen-copy and always-flip rules show no transition, majority rule does",
          (not det[0]) and (not det[31]) and det[24], f"(detected: {det})")
    use_mission("ising")

    print(f"\n{sum(results)}/{len(results)} checks passed")
    return all(results)


# ------------------------------------------------------------------- CLI
def main():
    ap = argparse.ArgumentParser(description="Discovery Engine V0")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("plan")
    w = sub.add_parser("work")
    w.add_argument("--budget-seconds", type=float, default=600)
    w.add_argument("--parallel", type=int, default=os.cpu_count() or 1)
    w.add_argument("--reclaim", action="store_true",
                   help="treat unfinished leases as dead (use when only one worker can exist)")
    for c in ("analyze", "verify", "status"):
        sub.add_parser(c)
    s = sub.add_parser("selftest")
    s.add_argument("--quick", action="store_true")
    a = ap.parse_args()

    if a.cmd == "selftest":
        sys.exit(0 if selftest(a.quick) else 1)
    log = Log()
    if a.cmd == "plan":
        print(plan(log))
    elif a.cmd == "work":
        print(f"completed {work(log, a.budget_seconds, a.parallel, a.reclaim)} jobs")
    elif a.cmd == "analyze":
        print("wrote", write_report(log))
    elif a.cmd == "status":
        st = {}
        for j in project(log.events).values():
            st[j["state"]] = st.get(j["state"], 0) + 1
        print(st or "empty")
    elif a.cmd == "verify":
        ok, n = verify_chain(log.events)
        bad = verify_artifacts(log)
        print(f"chain: {'OK' if ok else 'BROKEN at seq ' + str(n)} ({len(log.events)} events); "
              f"artifacts: {'OK' if not bad else bad}")
        sys.exit(0 if ok and not bad else 1)


if __name__ == "__main__":
    main()
