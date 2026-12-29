from __future__ import annotations

import os
from pathlib import Path
import subprocess

REPO_ROOT = Path(__file__).resolve().parents[3]


def test_dev_tests_materialize_the_declared_semver_baseline() -> None:
    profile = (REPO_ROOT / "makes" / "packages" / "bijux-canon-dev.mk").read_text(
        encoding="utf-8"
    )

    assert "SEMVER_BASELINE_REF := v0.3.9" in profile
    assert "TEST_PRE_TARGETS := bootstrap semver-baseline" in profile
    assert (
        '"refs/tags/$(SEMVER_BASELINE_REF):refs/tags/$(SEMVER_BASELINE_REF)"' in profile
    )


def test_ingest_security_subtargets_bootstrap_package_environment() -> None:
    profile = (REPO_ROOT / "makes" / "packages" / "bijux-canon-ingest.mk").read_text(
        encoding="utf-8"
    )

    assert "security-bandit" in profile
    assert "security-audit" in profile
    assert "security-deps" in profile


def test_index_typing_resolves_package_local_test_namespace() -> None:
    profile = (REPO_ROOT / "makes" / "packages" / "bijux-canon-index.mk").read_text(
        encoding="utf-8"
    )

    assert "MYPY_FLAGS        := --strict --explicit-package-bases" in profile
    assert "export MYPYPATH   := $(CURDIR)/stubs:$(CURDIR)" in profile


def test_runtime_category_lanes_do_not_apply_unit_coverage_floors() -> None:
    profile = (REPO_ROOT / "makes" / "packages" / "bijux-canon-runtime.mk").read_text(
        encoding="utf-8"
    )

    assert "test-e2e test-regression: PYTEST_ADDOPTS_EXTRA = --no-cov" in profile
    assert "WORKSPACE_EDITABLE_EXTRAS := $${EXTRAS:-dev,local-cpu}" in profile


def test_runtime_make_exports_dotenv_without_resolving_unrelated_versions(
    tmp_path: Path,
) -> None:
    (tmp_path / ".env").write_text(
        "BIJUX_TEST_RUNTIME_VALUE = configured\n", encoding="utf-8"
    )
    probe = tmp_path / "probe.mk"
    probe.write_text(
        "probe-runtime-environment:\n\t@printf '%s' \"$$BIJUX_TEST_RUNTIME_VALUE\"\n",
        encoding="utf-8",
    )
    resolver = tmp_path / "resolver"
    resolver.write_text(
        '#!/bin/sh\nprintf called >> "$DIAG_RESOLVER_LOG"\nexit 1\n',
        encoding="utf-8",
    )
    resolver.chmod(0o755)
    log = tmp_path / "resolver.log"
    result = subprocess.run(
        [
            "make",
            "--no-print-directory",
            "-f",
            str(REPO_ROOT / "makes/packages/bijux-canon-runtime.mk"),
            "-f",
            str(probe),
            f"SBOM_METADATA_PYTHON={resolver}",
            "probe-runtime-environment",
        ],
        cwd=tmp_path,
        env={**os.environ, "DIAG_RESOLVER_LOG": str(log)},
        check=True,
        capture_output=True,
        text=True,
        timeout=15,
    )
    assert result.stdout == "configured"
    assert not log.exists()


def test_runtime_api_workspace_is_initialized_before_application_imports() -> None:
    profile = (REPO_ROOT / "makes" / "packages" / "bijux-canon-runtime.mk").read_text(
        encoding="utf-8"
    )

    assert "api-test: api-test-workspace" in profile
    assert "openapi-drift: api-test-workspace" in profile
    assert (
        "api-test-workspace api-test openapi-drift api: export "
        "BIJUX_CANON_RUNTIME_WORKING_ROOT = $(API_TEST_WORKSPACE)"
    ) in profile
    assert "\nexport BIJUX_CANON_RUNTIME_WORKING_ROOT =" not in profile


def test_runtime_api_schema_path_is_rooted_after_shared_environment_loads() -> None:
    profile = (REPO_ROOT / "makes" / "packages" / "bijux-canon-runtime.mk").read_text(
        encoding="utf-8"
    )

    assert "override API_DIR = $(MONOREPO_ROOT)/apis/$(PROJECT_SLUG)/v2" in profile
    assert "RUNTIME_API_ROOT" not in profile


def test_compat_packages_install_security_tooling_without_stamp_shortcuts() -> None:
    profile = (REPO_ROOT / "makes" / "packages" / "compat-package.mk").read_text(
        encoding="utf-8"
    )

    assert "PACKAGE_INSTALL_STAMP ?=" not in profile
    assert "security-bandit" in profile
    assert "security-audit" in profile
    assert "security-deps" in profile


def test_agent_node_bootstrap_consumes_the_audited_repository_lock(
    tmp_path: Path,
) -> None:
    result = subprocess.run(
        [
            "make",
            "--no-print-directory",
            "-n",
            "-f",
            str(REPO_ROOT / "makes/packages/bijux-canon-agent.mk"),
            "-C",
            str(REPO_ROOT / "packages/bijux-canon-agent"),
            "node_deps",
            "API_NODE_DIR=" + str(tmp_path / "node"),
            "API_NODE_READY_MARKER=" + str(tmp_path / "node-ready"),
        ],
        check=True,
        capture_output=True,
        text=True,
    )
    assert 'case "npm-ci-sandbox" in' in result.stdout
    assert str(REPO_ROOT / "configs/package-lock.json") in result.stdout
    assert "npm ci --engine-strict" in result.stdout
