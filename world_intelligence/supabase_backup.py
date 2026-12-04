"""Optional private Supabase Storage persistence for evidence-store backups.

Credentials are read only from environment variables and are never logged.
The target bucket must be private and created in Supabase beforehand.
"""
import argparse
import json
import os
import tempfile
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

MAX_BACKUP_BYTES = 100 * 1024 * 1024


class _DenyRedirects(urllib.request.HTTPRedirectHandler):
    """Never forward authenticated Storage requests to another URL."""
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def configured():
    return all(os.environ.get(name) for name in (
        "SUPABASE_URL", "SUPABASE_SERVICE_ROLE_KEY", "SUPABASE_BACKUP_BUCKET"
    ))


def _safe_http_error(exc):
    """Return bounded server diagnostics without exposing request credentials."""
    try:
        raw = exc.read(4096).decode("utf-8", errors="replace")
        try:
            parsed = json.loads(raw)
            detail = parsed.get("message") or parsed.get("error_description") or parsed.get("error") or raw
        except (ValueError, AttributeError):
            detail = raw
        detail = " ".join(str(detail).split())[:300]
        return f"HTTP {exc.code}" + (f": {detail}" if detail else "")
    except Exception:
        return f"HTTP {exc.code}"


class SupabaseStorage:
    def __init__(self, base_url=None, service_key=None, bucket=None, opener=None):
        self.base_url = (base_url or os.environ.get("SUPABASE_URL", "")).rstrip("/")
        self.service_key = service_key or os.environ.get("SUPABASE_SERVICE_ROLE_KEY", "")
        self.bucket = bucket or os.environ.get("SUPABASE_BACKUP_BUCKET", "")
        self.opener = opener or urllib.request.build_opener(_DenyRedirects()).open
        parsed = urllib.parse.urlsplit(self.base_url)
        if (parsed.scheme != "https" or not parsed.netloc or parsed.username or parsed.password
                or parsed.path not in ("", "/") or parsed.query or parsed.fragment):
            raise ValueError("Supabase URL must be a credential-free HTTPS origin without path, query, or fragment")
        try:
            if parsed.port is not None and not 1 <= parsed.port <= 65535:
                raise ValueError("invalid Supabase URL port")
        except ValueError:
            raise ValueError("invalid Supabase URL port") from None
        if not self.service_key or not self.bucket:
            raise ValueError("Supabase service key and backup bucket are required")
        if "/" in self.bucket or self.bucket in (".", ".."):
            raise ValueError("invalid Supabase bucket name")

    def _url(self, object_path):
        parts = object_path.split("/")
        if not parts or any(part in ("", ".", "..") for part in parts):
            raise ValueError("invalid backup object path")
        encoded = "/".join(urllib.parse.quote(part, safe="") for part in parts)
        return f"{self.base_url}/storage/v1/object/{urllib.parse.quote(self.bucket, safe='')}/{encoded}"

    def upload(self, archive_path, object_path="evidence-store/latest.zip"):
        payload = Path(archive_path).read_bytes()
        if not payload or len(payload) > MAX_BACKUP_BYTES:
            raise ValueError("backup archive is empty or exceeds 100 MiB")
        request = urllib.request.Request(
            self._url(object_path), data=payload, method="POST",
            headers={
                "Authorization": f"Bearer {self.service_key}",
                "apikey": self.service_key,
                "Content-Type": "application/zip",
                "x-upsert": "true",
            },
        )
        with self.opener(request, timeout=30) as response:
            status = getattr(response, "status", 200)
            if status not in (200, 201):
                raise RuntimeError(f"Supabase Storage upload failed with HTTP {status}")
            response.read(4096)
        return {"uploaded": True, "object_path": object_path, "bytes": len(payload)}

    def download(self, archive_path, object_path="evidence-store/latest.zip"):
        request = urllib.request.Request(
            self._url(object_path),
            headers={
                "Authorization": f"Bearer {self.service_key}",
                "apikey": self.service_key,
            },
        )
        try:
            with self.opener(request, timeout=30) as response:
                payload = response.read(MAX_BACKUP_BYTES + 1)
        except urllib.error.HTTPError as exc:
            diagnostic = _safe_http_error(exc)
            # Supabase Storage may report a missing object as HTTP 400 rather
            # than 404. Only treat the explicit Object not found response as
            # an empty first-run store; preserve all other errors.
            if exc.code == 404 or (exc.code == 400 and "object not found" in diagnostic.lower()):
                return {"downloaded": False, "not_found": True, "object_path": object_path}
            raise RuntimeError(f"Supabase Storage download failed ({diagnostic})") from None
        if not payload or len(payload) > MAX_BACKUP_BYTES:
            raise ValueError("remote backup is empty or exceeds 100 MiB")
        destination = Path(archive_path)
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(payload)
        return {"downloaded": True, "object_path": object_path, "bytes": len(payload)}


def main():
    parser = argparse.ArgumentParser(description="Persist evidence backups in private Supabase Storage")
    sub = parser.add_subparsers(dest="command", required=True)
    upload = sub.add_parser("upload")
    upload.add_argument("--archive", required=True)
    upload.add_argument("--object", default="evidence-store/latest.zip")
    download = sub.add_parser("download")
    download.add_argument("--archive", required=True)
    download.add_argument("--object", default="evidence-store/latest.zip")
    restore = sub.add_parser("restore")
    restore.add_argument("--store", required=True)
    restore.add_argument("--object", default="evidence-store/latest.zip")
    args = parser.parse_args()
    client = SupabaseStorage()
    if args.command == "upload":
        result = client.upload(args.archive, args.object)
    elif args.command == "download":
        result = client.download(args.archive, args.object)
    else:
        from .backup import restore_backup
        with tempfile.TemporaryDirectory() as temporary:
            archive = Path(temporary) / "latest.zip"
            result = client.download(archive, args.object)
            if result.get("downloaded"):
                result["restore"] = restore_backup(archive, args.store)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
