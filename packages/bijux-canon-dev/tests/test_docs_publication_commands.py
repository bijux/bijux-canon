"""Exercise Canon's UI-owned documentation publication command boundary."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SITE_URL = "https://bijux.io/bijux-canon/"
SITE_DIR = "artifacts/root/docs/build-site"


class DocumentationPublicationCommandTests(unittest.TestCase):
    def setUp(self) -> None:
        artifacts = ROOT / "artifacts/tests/docs-publication"
        artifacts.mkdir(parents=True, exist_ok=True)
        self.directory = tempfile.TemporaryDirectory(dir=artifacts)
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name)
        self.ui = self.root / "accepted-ui"
        sync = self.ui / "v1/tooling/sync_docs.sh"
        sync.parent.mkdir(parents=True)
        sync.write_text('#!/usr/bin/env bash\nset -eu\ntest "$1" = --check\n')
        self.trace = self.root / "commands.jsonl"
        self.python = self.root / "publication-python"
        self.python.write_text(
            f"#!{sys.executable}\n"
            "import json, os, sys\n"
            "with open(os.environ['PUBLICATION_TRACE'], 'a') as stream:\n"
            "    stream.write(json.dumps(sys.argv[1:]) + '\\n')\n"
            "if os.environ.get('FAIL_PUBLICATION_STAGE') in sys.argv[1:]:\n"
            "    sys.exit(17)\n"
        )
        self.python.chmod(0o755)
        self.makefile = self.root / "Makefile"
        self.makefile.write_text(
            "export BIJUX_UI_ROOT := " + str(self.ui) + "\n"
            ".PHONY: bijux-ui-source\nbijux-ui-source:\n\t@true\n"
            "include " + str(ROOT / "makes/docs-publication.mk") + "\n"
        )
        self.environment = dict(os.environ, PUBLICATION_TRACE=str(self.trace))
        for key in ("DOCS_BUILD_SITE_URL", "DOCS_SITE_DIR", "FAIL_PUBLICATION_STAGE"):
            self.environment.pop(key, None)

    def invoke(
        self, target: str, *arguments: str, failure: str = ""
    ) -> subprocess.CompletedProcess[str]:
        environment = dict(self.environment)
        if failure:
            environment["FAIL_PUBLICATION_STAGE"] = failure
        return subprocess.run(
            [
                "make",
                "--no-print-directory",
                target,
                "DOCS_PUBLICATION_PYTHON=" + str(self.python),
                *arguments,
            ],
            check=False,
            cwd=self.root,
            env=environment,
            text=True,
            capture_output=True,
        )

    def commands(self) -> list[list[str]]:
        return (
            [json.loads(line) for line in self.trace.read_text().splitlines()]
            if self.trace.exists()
            else []
        )

    def test_build_and_verify_reject_other_url_or_output_before_publication(
        self,
    ) -> None:
        for target in ("gh-docs-build", "gh-docs-verify"):
            for assignment in (
                "DOCS_BUILD_SITE_URL=https://bijux.io/",
                "DOCS_SITE_DIR=artifacts/docs/site",
            ):
                with self.subTest(target=target, assignment=assignment):
                    result = self.invoke(target, assignment)
                    self.assertNotEqual(result.returncode, 0)
                    self.assertEqual(self.commands(), [])

    def test_build_binds_capture_render_and_admission_to_canon(self) -> None:
        result = self.invoke("gh-docs-build")
        self.assertEqual(result.returncode, 0, result.stderr)
        commands = self.commands()
        self.assertEqual(
            [command[1] for command in commands], ["capture", "render", "admit"]
        )
        for command in commands:
            self.assertEqual(command[command.index("--site-url") + 1], SITE_URL)
            self.assertEqual(command[command.index("--site-dir") + 1], SITE_DIR)
            self.assertIn("/v1/shared/bijux-docs/", command[0])
        self.assertEqual(
            commands[0][commands[0].index("--build-command") + 1], "make gh-docs-build"
        )
        self.assertEqual(
            commands[0][commands[0].index("--verify-command") + 1],
            "make gh-docs-verify",
        )

    def test_render_failure_prevents_admission(self) -> None:
        result = self.invoke("gh-docs-build", failure="render")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(
            [command[1] for command in self.commands()], ["capture", "render"]
        )

    def test_capture_failure_prevents_render_and_admission(self) -> None:
        result = self.invoke("gh-docs-build", failure="capture")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual([command[1] for command in self.commands()], ["capture"])

    def test_verify_does_not_rebuild_or_admit(self) -> None:
        result = self.invoke("gh-docs-verify")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual([command[1] for command in self.commands()], ["verify"])

    def test_install_selects_ui_renderer_and_frozen_legacy_recipe(self) -> None:
        result = self.invoke("gh-docs-install", "-n")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn(
            "/v1/shared/bijux-docs/tooling/security/install_publication_renderer.py",
            result.stdout,
        )
        self.assertIn("--recipe history-legacy", result.stdout)
        self.assertIn("UV_NO_CONFIG=1", result.stdout)
        self.assertNotIn("uv sync", result.stdout)


if __name__ == "__main__":
    unittest.main()
