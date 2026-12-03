import hashlib
import json
import tempfile
import unittest
import zipfile
from pathlib import Path

from world_intelligence.backup import create_backup, restore_backup


class EvidenceBackupTests(unittest.TestCase):
    def _store(self, root):
        raw = b"<feed>evidence</feed>"
        digest = hashlib.sha256(raw).hexdigest()
        raw_dir = Path(root) / "raw" / "sample"
        raw_dir.mkdir(parents=True)
        (raw_dir / f"{digest}.bin").write_bytes(raw)
        (raw_dir / f"{digest}.json").write_text(json.dumps({"sha256": digest, "raw_path": f"raw/sample/{digest}.bin"}))
        records = Path(root) / "records"
        records.mkdir()
        (records / "record.json").write_text(json.dumps({"source_id": "sample", "raw_snapshot_sha256": digest}))
        return digest

    def test_backup_restore_and_repeat_are_idempotent(self):
        with tempfile.TemporaryDirectory() as temporary:
            source = Path(temporary) / "source"
            target = Path(temporary) / "target"
            archive = Path(temporary) / "backup.zip"
            self._store(source)
            created = create_backup(source, archive)
            self.assertEqual(created["file_count"], 3)
            first = restore_backup(archive, target)
            self.assertEqual(first["restored_files"], 3)
            self.assertEqual(first["already_present"], 0)
            second = restore_backup(archive, target)
            self.assertEqual(second["restored_files"], 3)
            self.assertEqual(second["already_present"], 3)

    def test_rejects_corrupted_archive_payload(self):
        with tempfile.TemporaryDirectory() as temporary:
            source = Path(temporary) / "source"
            archive = Path(temporary) / "backup.zip"
            self._store(source)
            create_backup(source, archive)
            with zipfile.ZipFile(archive, "a") as handle:
                handle.writestr("records/record.json", b'{"tampered":true}')
            with self.assertRaises(ValueError):
                restore_backup(archive, Path(temporary) / "target")

    def test_restore_refuses_conflicting_existing_file(self):
        with tempfile.TemporaryDirectory() as temporary:
            source = Path(temporary) / "source"
            target = Path(temporary) / "target"
            archive = Path(temporary) / "backup.zip"
            self._store(source)
            create_backup(source, archive)
            target_records = target / "records"
            target_records.mkdir(parents=True)
            (target_records / "record.json").write_text('{"different":true}')
            with self.assertRaises(RuntimeError):
                restore_backup(archive, target)

    def test_backup_refuses_symlinks(self):
        with tempfile.TemporaryDirectory() as temporary:
            source = Path(temporary) / "source"
            source.mkdir()
            (source / "records").mkdir()
            outside = Path(temporary) / "outside"
            outside.write_text("private")
            (source / "records" / "link.json").symlink_to(outside)
            with self.assertRaises(ValueError):
                create_backup(source, Path(temporary) / "backup.zip")


if __name__ == "__main__":
    unittest.main()
