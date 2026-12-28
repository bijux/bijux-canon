"""Exercise qualification invariants with represented build/verify commands."""

from __future__ import annotations

from collections.abc import Callable
import json
from pathlib import Path
import subprocess
import tempfile
from typing import cast
import unittest
from unittest.mock import patch

from bijux_canon_dev.docs import publication, qualification

ROOT = Path(__file__).resolve().parents[3]


class DocumentationQualificationTests(unittest.TestCase):
    def setUp(self) -> None:
        directory = ROOT / "artifacts/docs-qualification-tests"
        directory.mkdir(parents=True, exist_ok=True)
        temporary = tempfile.TemporaryDirectory(dir=directory)
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        files = {
            ".gitignore": "artifacts/\n",
            "uv.lock": "reviewed lock\n",
            ".github/standards/bijux-std.sha": "a" * 40 + "\n",
            ".github/standards/bijux-docs.sha": "b" * 40 + "\n",
        }
        for name, body in files.items():
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(body)
        for arguments in (
            ["init", "--quiet"],
            ["add", "--", *files],
            [
                "-c",
                "user.name=Bijux qualification",
                "-c",
                "user.email=qualification@example.invalid",
                "commit",
                "--quiet",
                "-m",
                "test(docs): bind qualification fixture",
            ],
        ):
            subprocess.run(
                ["git", "-C", str(self.root), *arguments],
                check=True,
                capture_output=True,
            )

    def build(self, root: Path) -> None:
        site = root / publication.SITE_DIR
        site.mkdir(parents=True)
        (site / "index.html").write_text("<h1>Represented artifact</h1>\n")
        manifest = root / publication.MANIFEST
        manifest.parent.mkdir(parents=True, exist_ok=True)
        manifest.write_text(json.dumps({"schema": 1}))

    def run_qualification(
        self, verify: Callable[[Path], None] | None = None
    ) -> dict[str, object]:
        with (
            patch.object(publication, "build", side_effect=self.build) as build,
            patch.object(publication, "verify", side_effect=verify) as check,
        ):
            result = qualification.qualify(self.root)
            build.assert_called_once_with(self.root)
            check.assert_called_once_with(self.root)
        return result

    def test_build_once_verify_same_bytes_and_pending_reader_without_deployment(
        self,
    ) -> None:
        result = self.run_qualification()
        self.assertEqual(result["producer_verification"], "passed")
        self.assertEqual(result["reader_verification"], "pending")
        self.assertFalse(result["deployment_performed"])
        self.assertEqual(
            cast(dict[str, str], result["dependency_locks"])["uv.lock"],
            qualification.locks(self.root)["uv.lock"],
        )
        self.assertEqual(
            json.loads((self.root / qualification.REPORT).read_text()), result
        )

    def test_verifier_cannot_rewrite_the_built_artifact(self) -> None:
        def mutate(root: Path) -> None:
            (root / publication.SITE_DIR / "index.html").write_text("different")

        with self.assertRaisesRegex(ValueError, "changed the built artifact"):
            self.run_qualification(mutate)
        self.assertFalse((self.root / qualification.REPORT).exists())

    def test_lock_changes_fail_without_success_receipt(self) -> None:
        def mutate(root: Path) -> None:
            (root / "uv.lock").write_text("different dependency graph")

        with self.assertRaisesRegex(ValueError, "dependency locks"):
            self.run_qualification(mutate)
        self.assertFalse((self.root / qualification.REPORT).exists())

    def test_untracked_or_modified_source_is_not_a_clean_checkout_qualification(
        self,
    ) -> None:
        for name in ("new.py", ".gitignore"):
            with self.subTest(name=name):

                def mutate(root: Path, name: str = name) -> None:
                    (root / name).write_text("changed source")

                with self.assertRaisesRegex(ValueError, "source"):
                    self.run_qualification(mutate)
                self.assertFalse((self.root / qualification.REPORT).exists())
                if name == "new.py":
                    (self.root / name).unlink()
                site = self.root / publication.SITE_DIR
                (site / "index.html").unlink()
                site.rmdir()

    def test_failed_build_or_verification_never_creates_success_receipt(self) -> None:
        for operation in ("build", "verify"):
            failure = ValueError("failed")
            build_effect = failure if operation == "build" else self.build
            with (
                self.subTest(operation=operation),
                patch.object(publication, "build", side_effect=build_effect),
                patch.object(publication, "verify", side_effect=failure),
                self.assertRaisesRegex(ValueError, "failed"),
            ):
                qualification.qualify(self.root)
            self.assertFalse((self.root / qualification.REPORT).exists())

    def test_site_and_lock_aliases_refuse(self) -> None:
        self.build(self.root)
        site = self.root / publication.SITE_DIR
        (site / "alias.html").symlink_to(site / "index.html")
        with self.assertRaisesRegex(ValueError, "alias"):
            qualification.files(site)
        (self.root / "uv.lock").unlink()
        (self.root / "uv.lock").symlink_to(self.root / ".gitignore")
        with self.assertRaisesRegex(ValueError, "ordinary"):
            qualification.locks(self.root)

    def test_foreign_report_is_preserved(self) -> None:
        target = self.root / qualification.REPORT
        target.parent.mkdir(parents=True)
        target.write_text("preserve prior evidence")
        with self.assertRaises(FileExistsError):
            self.run_qualification()
        self.assertEqual(target.read_text(), "preserve prior evidence")
