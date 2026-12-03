"""Portable, integrity-checked backups for the append-only evidence store."""
import argparse
import hashlib
import json
import os
import tempfile
import zipfile
from pathlib import Path, PurePosixPath

STORE_DIRS = ("raw", "records", "claims", "entity_mentions", "signal_candidates")
MAX_ARCHIVE_BYTES = 100 * 1024 * 1024
MAX_ENTRIES = 100_000


def _sha256(data):
    return hashlib.sha256(data).hexdigest()


def _store_files(root):
    root = Path(root)
    files = []
    for dirname in STORE_DIRS:
        base = root / dirname
        if not base.exists():
            continue
        for path in sorted(base.rglob("*")):
            if path.is_symlink():
                raise ValueError("store backup refuses symbolic links")
            if path.is_file():
                files.append(path)
    return files


def create_backup(store_path, archive_path):
    root = Path(store_path)
    destination = Path(archive_path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    entries = {}
    for path in _store_files(root):
        relative = path.relative_to(root).as_posix()
        if relative.startswith("/") or ".." in PurePosixPath(relative).parts:
            raise ValueError("unsafe store path")
        data = path.read_bytes()
        entries[relative] = {"sha256": _sha256(data), "size": len(data)}

    manifest = {
        "format": "universe-evidence-store-backup",
        "version": 1,
        "files": entries,
    }
    fd, temporary = tempfile.mkstemp(prefix=destination.name + ".", suffix=".tmp", dir=destination.parent)
    os.close(fd)
    try:
        with zipfile.ZipFile(temporary, "w", compression=zipfile.ZIP_DEFLATED) as archive:
            archive.writestr("manifest.json", json.dumps(manifest, sort_keys=True, indent=2) + "\n")
            for relative in sorted(entries):
                archive.write(root / relative, relative)
        os.replace(temporary, destination)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)
    return {"archive": str(destination), "file_count": len(entries), "manifest_sha256": _sha256(json.dumps(manifest, sort_keys=True).encode())}


def restore_backup(archive_path, store_path):
    archive_path = Path(archive_path)
    root = Path(store_path)
    with zipfile.ZipFile(archive_path, "r") as archive:
        infos = archive.infolist()
        if len(infos) > MAX_ENTRIES:
            raise ValueError("backup contains too many entries")
        if sum(info.file_size for info in infos) > MAX_ARCHIVE_BYTES:
            raise ValueError("backup exceeds uncompressed size limit")
        names = [info.filename for info in infos]
        if len(names) != len(set(names)):
            raise ValueError("backup contains duplicate paths")
        if "manifest.json" not in names:
            raise ValueError("backup manifest is missing")
        try:
            manifest = json.loads(archive.read("manifest.json"))
        except (json.JSONDecodeError, UnicodeDecodeError):
            raise ValueError("backup manifest is invalid") from None
        if manifest.get("format") != "universe-evidence-store-backup" or manifest.get("version") != 1:
            raise ValueError("unsupported backup format")
        expected = manifest.get("files")
        if not isinstance(expected, dict):
            raise ValueError("backup file manifest is invalid")
        expected_names = set(expected) | {"manifest.json"}
        if set(names) != expected_names:
            raise ValueError("backup entries do not match manifest")
        staged = []
        for relative, metadata in expected.items():
            parts = PurePosixPath(relative).parts
            if not parts or parts[0] not in STORE_DIRS or any(part in ("", ".", "..") for part in parts):
                raise ValueError("backup contains an unsafe path")
            info = archive.getinfo(relative)
            if info.is_dir() or (info.external_attr >> 16) & 0o170000 == 0o120000:
                raise ValueError("backup contains a non-regular file")
            data = archive.read(relative)
            if len(data) != metadata.get("size") or _sha256(data) != metadata.get("sha256"):
                raise ValueError("backup file failed integrity verification")
            if parts[0] == "raw" and parts[-1].endswith(".bin"):
                expected_hash = Path(parts[-1]).stem
                if expected_hash != _sha256(data):
                    raise ValueError("raw evidence filename does not match its content hash")
            elif parts[-1].endswith(".json"):
                try:
                    json.loads(data)
                except (json.JSONDecodeError, UnicodeDecodeError):
                    raise ValueError("backup contains invalid JSON") from None
            staged.append((root.joinpath(*parts), data))

    # Validate every conflict before writing any file.
    already_present = 0
    for destination, data in staged:
        if destination.exists():
            if destination.read_bytes() != data:
                raise RuntimeError("restore conflict: existing store file differs")
            already_present += 1
    for destination, data in staged:
        if destination.exists():
            continue
        destination.parent.mkdir(parents=True, exist_ok=True)
        fd, temporary = tempfile.mkstemp(prefix=destination.name + ".", suffix=".tmp", dir=destination.parent)
        try:
            with os.fdopen(fd, "wb") as handle:
                handle.write(data)
                handle.flush()
                os.fsync(handle.fileno())
            os.replace(temporary, destination)
        finally:
            if os.path.exists(temporary):
                os.unlink(temporary)
    return {"restored_files": len(staged), "already_present": already_present}


def main():
    parser = argparse.ArgumentParser(description="Create or restore a verified evidence-store backup")
    subparsers = parser.add_subparsers(dest="command", required=True)
    export_parser = subparsers.add_parser("export")
    export_parser.add_argument("--store", required=True)
    export_parser.add_argument("--archive", required=True)
    restore_parser = subparsers.add_parser("restore")
    restore_parser.add_argument("--archive", required=True)
    restore_parser.add_argument("--store", required=True)
    args = parser.parse_args()
    if args.command == "export":
        result = create_backup(args.store, args.archive)
    else:
        result = restore_backup(args.archive, args.store)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
