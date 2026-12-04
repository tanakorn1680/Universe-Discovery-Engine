import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from world_intelligence.supabase_backup import SupabaseStorage, configured


class FakeResponse:
    status = 200

    def __init__(self, body=b"ok"):
        self.body = body

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False

    def read(self, size=-1):
        return self.body[:size]


class SupabaseBackupTests(unittest.TestCase):
    def setUp(self):
        self.calls = []

        def opener(request, timeout=30):
            self.calls.append((request, timeout))
            return FakeResponse(b"archive-data")

        self.client = SupabaseStorage(
            "https://project.supabase.co", "secret-test-key", "private-backups", opener
        )

    def test_requires_https_and_rejects_credentials_in_url(self):
        with self.assertRaises(ValueError):
            SupabaseStorage("http://project.supabase.co", "key", "bucket")
        with self.assertRaises(ValueError):
            SupabaseStorage("https://user:pass@project.supabase.co", "key", "bucket")
        for url in (
            "https://project.supabase.co/storage/v1",
            "https://project.supabase.co?redirect=1",
            "https://project.supabase.co#fragment",
        ):
            with self.subTest(url=url), self.assertRaises(ValueError):
                SupabaseStorage(url, "key", "bucket")

    def test_upload_uses_private_authenticated_upsert(self):
        with tempfile.TemporaryDirectory() as tmp:
            archive = Path(tmp) / "backup.zip"
            archive.write_bytes(b"zip-content")
            result = self.client.upload(archive)
        request, timeout = self.calls[-1]
        self.assertEqual(request.method, "POST")
        self.assertEqual(request.get_header("Authorization"), "Bearer secret-test-key")
        self.assertEqual(request.get_header("X-upsert"), "true")
        self.assertEqual(timeout, 30)
        self.assertTrue(result["uploaded"])

    def test_download_writes_remote_backup(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "restore.zip"
            result = self.client.download(target)
            self.assertEqual(target.read_bytes(), b"archive-data")
        self.assertTrue(result["downloaded"])
        self.assertEqual(self.calls[-1][0].get_method(), "GET")

    def test_object_path_traversal_is_rejected(self):
        for path in ("../escape.zip", "folder//file.zip", "folder/./file.zip"):
            with self.subTest(path=path), self.assertRaises(ValueError):
                self.client._url(path)

    def test_download_returns_not_found_for_missing_remote_object(self):
        import urllib.error

        def missing(request, timeout=30):
            raise urllib.error.HTTPError(request.full_url, 404, "missing", {}, None)

        client = SupabaseStorage(
            "https://project.supabase.co", "secret-test-key", "private-backups", missing
        )
        with tempfile.TemporaryDirectory() as tmp:
            result = client.download(Path(tmp) / "missing.zip")
        self.assertTrue(result["not_found"])
        self.assertFalse(result["downloaded"])

    def test_download_returns_not_found_for_supabase_400_object_not_found(self):
        import io
        import urllib.error

        def missing(request, timeout=30):
            body = io.BytesIO(b'{"statusCode":"404","error":"Not Found","message":"Object not found"}')
            raise urllib.error.HTTPError(request.full_url, 400, "bad request", {}, body)

        client = SupabaseStorage(
            "https://project.supabase.co", "secret-test-key", "private-backups", missing
        )
        with tempfile.TemporaryDirectory() as tmp:
            result = client.download(Path(tmp) / "missing.zip")
        self.assertTrue(result["not_found"])
        self.assertFalse(result["downloaded"])

    def test_download_rejects_oversized_remote_archive(self):
        def oversized(request, timeout=30):
            return FakeResponse(b"x" * (100 * 1024 * 1024 + 1))

        client = SupabaseStorage(
            "https://project.supabase.co", "secret-test-key", "private-backups", oversized
        )
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                client.download(Path(tmp) / "oversized.zip")

    def test_credentials_are_detected_without_printing_them(self):
        with patch.dict(os.environ, {
            "SUPABASE_URL": "https://project.supabase.co",
            "SUPABASE_SERVICE_ROLE_KEY": "secret",
            "SUPABASE_BACKUP_BUCKET": "private-backups",
        }):
            self.assertTrue(configured())


if __name__ == "__main__":
    unittest.main()
