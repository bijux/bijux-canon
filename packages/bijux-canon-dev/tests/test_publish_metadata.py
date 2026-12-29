from __future__ import annotations

import os
from pathlib import Path
import sys
import tomllib
from typing import Any, TypedDict, cast

from packaging.requirements import Requirement
from packaging.utils import canonicalize_name
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from bijux_canon_dev.release.extras_matrix import CAPABILITY_MODULES

REPO_ROOT = Path(__file__).resolve().parents[3]
PACKAGE_ROOT = REPO_ROOT / "packages"
CHANGELOG_URL_PREFIX = "https://github.com/bijux/bijux-canon/blob/main/"
PUBLIC_RELEASE_VERSION = "0.4.0"
REQUIRED_PUBLIC_URLS = {
    "Homepage",
    "Website",
    "Repository",
    "Documentation",
    "Issues",
    "Changelog",
    "Security",
}
BIJUX_SITE_URL = "https://bijux.io/"
BIJUX_CANON_DOCS_URL = "https://bijux.io/bijux-canon/"
PACKAGE_MAP_URL = "https://bijux.io/bijux-canon/01-bijux-canon/foundation/package-map/"
COMPATIBILITY_GUIDE_URL = (
    "https://bijux.io/bijux-canon/08-compat-packages/migration/migration-guidance/"
)
LEGACY_NAME_MAP_URL = (
    "https://bijux.io/bijux-canon/08-compat-packages/catalog/legacy-name-map/"
)
README_BADGE_MARKER = "https://img.shields.io"
EXPECTED_BADGE_COUNT = 20
FORBIDDEN_STANDALONE_DOC_URLS = (
    "https://bijux.io/06-bijux-canon-runtime/",
    "https://bijux.io/05-bijux-canon-agent/",
    "https://bijux.io/02-bijux-canon-ingest/",
    "https://bijux.io/04-bijux-canon-reason/",
    "https://bijux.io/03-bijux-canon-index/",
    "https://bijux.io/bijux-canon-dev/",
)


class CompatibilityPackageExpectation(TypedDict):
    distribution: str
    canonical: str
    script: str
    semantics_heading: str
    retired_repo: str | None


class CanonicalPackageExpectation(TypedDict):
    compatibility_packages: list[str]
    retired_repos: list[str]


COMPATIBILITY_PACKAGES: dict[str, CompatibilityPackageExpectation] = {
    "compat-bijux-canon": {
        "distribution": "bijux-canon",
        "canonical": "bijux-canon-runtime",
        "script": "bijux-canon",
        "semantics_heading": "## Runtime Semantics",
        "retired_repo": None,
    },
    "compat-agentic-flows": {
        "distribution": "agentic-flows",
        "canonical": "bijux-canon-runtime",
        "script": "agentic-flows",
        "semantics_heading": "## Runtime Semantics",
        "retired_repo": "https://github.com/bijux/agentic-flows",
    },
    "compat-bijux-agent": {
        "distribution": "bijux-agent",
        "canonical": "bijux-canon-agent",
        "script": "bijux-agent",
        "semantics_heading": "## Agent Semantics",
        "retired_repo": "https://github.com/bijux/bijux-agent",
    },
    "compat-bijux-rag": {
        "distribution": "bijux-rag",
        "canonical": "bijux-canon-ingest",
        "script": "bijux-rag",
        "semantics_heading": "## Preparation Semantics",
        "retired_repo": "https://github.com/bijux/bijux-rag",
    },
    "compat-bijux-rar": {
        "distribution": "bijux-rar",
        "canonical": "bijux-canon-reason",
        "script": "bijux-rar",
        "semantics_heading": "## Reasoning Semantics",
        "retired_repo": "https://github.com/bijux/bijux-rar",
    },
    "compat-bijux-vex": {
        "distribution": "bijux-vex",
        "canonical": "bijux-canon-index",
        "script": "bijux-vex",
        "semantics_heading": "## Index Semantics",
        "retired_repo": "https://github.com/bijux/bijux-vex",
    },
}
CANONICAL_PACKAGES: dict[str, CanonicalPackageExpectation] = {
    "bijux-canon-runtime": {
        "compatibility_packages": ["bijux-canon", "agentic-flows"],
        "retired_repos": ["https://github.com/bijux/agentic-flows"],
    },
    "bijux-canon-agent": {
        "compatibility_packages": ["bijux-agent"],
        "retired_repos": ["https://github.com/bijux/bijux-agent"],
    },
    "bijux-canon-ingest": {
        "compatibility_packages": ["bijux-rag"],
        "retired_repos": ["https://github.com/bijux/bijux-rag"],
    },
    "bijux-canon-reason": {
        "compatibility_packages": ["bijux-rar"],
        "retired_repos": ["https://github.com/bijux/bijux-rar"],
    },
    "bijux-canon-index": {
        "compatibility_packages": ["bijux-vex"],
        "retired_repos": ["https://github.com/bijux/bijux-vex"],
    },
}


def _package_pyprojects() -> list[Path]:
    return sorted(PACKAGE_ROOT.glob("*/pyproject.toml"))


def _project_table(pyproject_path: Path) -> dict[str, Any]:
    with pyproject_path.open("rb") as handle:
        data = tomllib.load(handle)
    return cast(dict[str, Any], data["project"])


def _workspace_metadata() -> dict[str, Any]:
    with (REPO_ROOT / "pyproject.toml").open("rb") as handle:
        data = tomllib.load(handle)
    return cast(dict[str, Any], data["tool"]["bijux_canon"])


def _package_path(package_name: str) -> Path:
    workspace = _workspace_metadata()
    package_dirs = cast(dict[str, str], workspace["package_dirs"])
    return REPO_ROOT / package_dirs[package_name]


def _shared_docs_url(package_name: str) -> str:
    canonical_docs_urls = {
        "bijux-canon-runtime": "06-bijux-canon-runtime",
        "bijux-canon-agent": "05-bijux-canon-agent",
        "bijux-canon-ingest": "02-bijux-canon-ingest",
        "bijux-canon-reason": "04-bijux-canon-reason",
        "bijux-canon-index": "03-bijux-canon-index",
    }
    return f"{BIJUX_CANON_DOCS_URL}{canonical_docs_urls[package_name]}/"


def _compat_docs_url(distribution_name: str) -> str:
    return f"{BIJUX_CANON_DOCS_URL}08-compat-packages/catalog/{distribution_name}/"


def _distribution_name(package_name: str) -> str:
    if package_name in COMPATIBILITY_PACKAGES:
        return str(COMPATIBILITY_PACKAGES[package_name]["distribution"])
    return package_name


def test_all_packages_have_package_local_changelogs() -> None:
    missing = [
        pyproject_path.parent.name
        for pyproject_path in _package_pyprojects()
        if not (pyproject_path.parent / "CHANGELOG.md").exists()
    ]
    assert not missing, f"missing package changelog files: {', '.join(missing)}"


def test_project_changelog_urls_point_to_checked_in_files() -> None:
    broken: list[str] = []
    for pyproject_path in _package_pyprojects():
        project = _project_table(pyproject_path)
        changelog_url = str(project.get("urls", {}).get("Changelog", ""))
        if not changelog_url.startswith(CHANGELOG_URL_PREFIX):
            broken.append(
                f"{pyproject_path.parent.name}: missing or invalid Changelog URL"
            )
            continue
        relative_path = changelog_url.removeprefix(CHANGELOG_URL_PREFIX)
        if not (REPO_ROOT / relative_path).exists():
            broken.append(f"{pyproject_path.parent.name}: {relative_path}")
    assert not broken, "broken changelog metadata:\n" + "\n".join(broken)


def test_typed_packages_ship_py_typed_markers() -> None:
    missing: list[str] = []
    for pyproject_path in _package_pyprojects():
        project = _project_table(pyproject_path)
        classifiers = set(project.get("classifiers", []))
        if "Typing :: Typed" not in classifiers:
            continue
        if not list((pyproject_path.parent / "src").glob("*/py.typed")):
            missing.append(pyproject_path.parent.name)
    assert not missing, f"typed packages missing py.typed markers: {', '.join(missing)}"


def test_public_release_matrix_excludes_internal_dev_package() -> None:
    workspace = _workspace_metadata()
    public_packages = workspace["public_release_packages"]
    internal_packages = workspace["internal_support_packages"]

    assert len(public_packages) == 11
    assert "bijux-canon-dev" not in public_packages
    assert internal_packages == ["bijux-canon-dev"]


def test_public_release_packages_are_aligned_to_public_release_version() -> None:
    workspace = _workspace_metadata()
    public_packages = set(workspace["public_release_packages"])
    package_dirs = workspace["package_dirs"]

    misaligned: list[str] = []
    for package_name in public_packages:
        pyproject_path = REPO_ROOT / package_dirs[package_name] / "pyproject.toml"
        with pyproject_path.open("rb") as handle:
            data = tomllib.load(handle)
        version_config = data.get("tool", {}).get("hatch", {}).get("version", {})
        fallback = version_config.get("fallback-version")
        if fallback != PUBLIC_RELEASE_VERSION:
            misaligned.append(f"{package_name}: fallback-version={fallback!r}")
    assert not misaligned, "public release version alignment failed:\n" + "\n".join(
        misaligned
    )


def test_runtime_build_metadata_binds_canonical_peers_to_its_version() -> None:
    pyproject = _package_path("bijux-canon-runtime") / "pyproject.toml"
    data = tomllib.loads(pyproject.read_text(encoding="utf-8"))
    project = cast(dict[str, Any], data["project"])
    custom = data["tool"]["hatch"]["metadata"]["hooks"]["custom"]

    assert "dependencies" in project["dynamic"]
    assert "dependencies" not in project
    assert custom["same-version-dependencies"] == [
        "bijux-canon-agent",
        "bijux-canon-ingest",
        "bijux-canon-reason",
        "bijux-canon-index",
    ]
    assert custom["external-dependencies"] == [
        "bijux-cli>=0.3.6,<0.5.0",
        "duckdb>=1.1.3,<2.0.0",
        "pydantic>=2.0.2,<3.0.0",
    ]
    runtime_extras = cast(dict[str, list[str]], project["optional-dependencies"])
    local_cpu = {
        canonicalize_name(Requirement(value).name)
        for value in runtime_extras["local-cpu"]
    }
    assert local_cpu == {"faiss-cpu", "numpy", "sentence-transformers", "torch"}

    index_project = _project_table(
        _package_path("bijux-canon-index") / "pyproject.toml"
    )
    index_extras = cast(dict[str, list[str]], index_project["optional-dependencies"])
    index_local_cpu = {
        canonicalize_name(Requirement(value).name)
        for value in index_extras["local-cpu"]
    }
    assert index_local_cpu == local_cpu


def test_http_surface_packages_declare_only_owned_http_dependencies() -> None:
    fastapi_surface_packages = {
        "bijux-canon-ingest",
        "bijux-canon-reason",
        "bijux-canon-index",
    }

    for package_name in fastapi_surface_packages:
        project = _project_table(_package_path(package_name) / "pyproject.toml")
        dependencies = set(cast(list[str], project.get("dependencies", [])))
        assert "fastapi>=0.138,<1.0" in dependencies
        assert "starlette>=1.3.1,<2.0" not in dependencies

    runtime_pyproject = _package_path("bijux-canon-runtime") / "pyproject.toml"
    with runtime_pyproject.open("rb") as handle:
        runtime_data = tomllib.load(handle)

    runtime_project = cast(dict[str, Any], runtime_data["project"])
    runtime_dependencies = set(cast(list[str], runtime_project.get("dependencies", [])))
    assert "fastapi>=0.128,<1.0" not in runtime_dependencies
    assert "starlette>=1.3.1,<2.0" not in runtime_dependencies

    optional_dependencies = cast(
        dict[str, list[str]], runtime_project.get("optional-dependencies", {})
    )
    api_dependencies = set(optional_dependencies.get("api", []))
    assert "fastapi>=0.128,<1.0" in api_dependencies
    assert "starlette>=1.3.1,<2.0" in api_dependencies


def test_advertised_extras_install_owned_capabilities() -> None:
    empty_extras: list[str] = []
    for pyproject_path in _package_pyprojects():
        project = _project_table(pyproject_path)
        extras = cast(dict[str, list[str]], project.get("optional-dependencies", {}))
        empty_extras.extend(
            f"{pyproject_path.parent.name}[{extra_name}]"
            for extra_name, dependencies in extras.items()
            if not dependencies
        )
    assert not empty_extras, "advertised empty extras: " + ", ".join(empty_extras)

    agent_project = _project_table(
        _package_path("bijux-canon-agent") / "pyproject.toml"
    )
    agent_extras = cast(dict[str, list[str]], agent_project["optional-dependencies"])
    document_readers = {
        canonicalize_name(Requirement(dependency).name)
        for dependency in agent_extras["document_readers"]
    }
    compatibility_alias = {
        canonicalize_name(Requirement(dependency).name)
        for dependency in agent_extras["extra"]
    }

    assert compatibility_alias == document_readers
    assert {"pillow", "pymupdf", "pytesseract"} <= document_readers
    assert "openpyxl" not in document_readers
    assert "lxml" not in document_readers

    documentation = {
        canonicalize_name(Requirement(dependency).name)
        for dependency in agent_extras["doc"]
    }
    assert documentation == {"mkdocs", "mkdocs-material", "mkdocstrings"}
    assert CAPABILITY_MODULES[("bijux-canon-agent", "doc")] == (
        "mkdocs",
        "material",
        "mkdocstrings",
    )

    reason_project = _project_table(
        _package_path("bijux-canon-reason") / "pyproject.toml"
    )
    reason_extras = cast(dict[str, list[str]], reason_project["optional-dependencies"])
    assert "llm" not in reason_extras


def test_development_docs_omit_unconfigured_imaging_without_removing_ocr() -> None:
    for name in ("bijux-canon-agent", "bijux-canon-reason"):
        project = _project_table(_package_path(name) / "pyproject.toml")
        extras = cast(dict[str, list[str]], project["optional-dependencies"])
        material = [
            Requirement(value)
            for value in extras["dev"]
            if canonicalize_name(Requirement(value).name) == "mkdocs-material"
        ]
        assert len(material) == 1
        assert material[0].extras == set()

    for path in (REPO_ROOT / "mkdocs.yml", REPO_ROOT / "mkdocs.shared.yml"):
        config = yaml.load(path.read_text(encoding="utf-8"), Loader=yaml.BaseLoader)
        plugins = config.get("plugins", [])
        names = {
            name
            for plugin in plugins
            for name in ([plugin] if isinstance(plugin, str) else plugin.keys())
        }
        assert "social" not in names

    agent = _project_table(_package_path("bijux-canon-agent") / "pyproject.toml")
    extras = cast(dict[str, list[str]], agent["optional-dependencies"])
    for extra in ("document_readers", "extra"):
        names = {canonicalize_name(Requirement(value).name) for value in extras[extra]}
        assert {"pillow", "pytesseract", "pymupdf"} <= names


def test_workspace_packages_use_shared_repository_release_tags() -> None:
    workspace = _workspace_metadata()
    package_dirs = workspace["package_dirs"]

    mismatches: list[str] = []
    for package_name, package_dir in sorted(package_dirs.items()):
        pyproject_path = REPO_ROOT / package_dir / "pyproject.toml"
        with pyproject_path.open("rb") as handle:
            data = tomllib.load(handle)
        version_config = data.get("tool", {}).get("hatch", {}).get("version", {})
        if version_config.get("tag-pattern") != "^v(?P<version>.*)$":
            mismatches.append(
                f"{package_name}: tag-pattern={version_config.get('tag-pattern')!r}"
            )
        raw_options = version_config.get("raw-options", {})
        describe_command = raw_options.get("git_describe_command")
        if describe_command != "git describe --dirty --tags --long --match 'v*'":
            mismatches.append(
                f"{package_name}: git_describe_command={describe_command!r}"
            )

    assert not mismatches, "workspace release tag configuration failed:\n" + "\n".join(
        mismatches
    )


def test_workspace_manifest_declares_root_uv_contract() -> None:
    with (REPO_ROOT / "pyproject.toml").open("rb") as handle:
        manifest = tomllib.load(handle)

    workspace = manifest["tool"]["bijux_canon"]
    dependency_groups = manifest["dependency-groups"]
    uv_sources = manifest["tool"]["uv"]["sources"]

    dev_group = set(dependency_groups["dev"])
    assert "bijux-canon-dev[dev]" in dev_group
    assert "mkdocs-material==9.8.2" in dev_group
    docs_group = set(dependency_groups["docs"])
    assert "mkdocs-material==9.8.2" in docs_group
    assert "pymdown-extensions==13.1.2; python_full_version >= '3.11.5'" in docs_group
    assert uv_sources["bijux-canon-dev"] == {"workspace": True}
    assert set(workspace["package_dirs"]) == set(workspace["packages"])


def test_public_release_packages_share_required_project_urls() -> None:
    workspace = _workspace_metadata()
    public_packages = set(workspace["public_release_packages"])

    missing: list[str] = []
    for package_name in sorted(public_packages):
        pyproject_path = _package_path(package_name) / "pyproject.toml"
        project = _project_table(pyproject_path)
        url_keys = set(project.get("urls", {}))
        missing_keys = sorted(REQUIRED_PUBLIC_URLS - url_keys)
        if missing_keys:
            missing.append(f"{package_name}: {', '.join(missing_keys)}")
    assert not missing, "public package URLs are incomplete:\n" + "\n".join(missing)


def test_public_release_packages_prioritize_bijux_site_urls() -> None:
    workspace = _workspace_metadata()
    public_packages = set(workspace["public_release_packages"])

    failures: list[str] = []
    for package_name in sorted(public_packages):
        project = _project_table(_package_path(package_name) / "pyproject.toml")
        urls = project.get("urls", {})
        for key in ("Homepage", "Website", "Documentation"):
            value = str(urls.get(key, ""))
            if not value.startswith(BIJUX_SITE_URL):
                failures.append(f"{package_name}: {key} should point to bijux.io")
    assert not failures, (
        "public package URLs should prioritize bijux.io:\n" + "\n".join(failures)
    )


def test_public_release_packages_use_shared_handbook_paths_for_docs() -> None:
    workspace = _workspace_metadata()
    public_packages = set(workspace["public_release_packages"])

    failures: list[str] = []
    for package_name in sorted(public_packages):
        urls = _project_table(_package_path(package_name) / "pyproject.toml").get(
            "urls", {}
        )
        if package_name in CANONICAL_PACKAGES:
            expected_docs_url = _shared_docs_url(package_name)
        else:
            expected_docs_url = _compat_docs_url(
                COMPATIBILITY_PACKAGES[package_name]["distribution"]
            )

        for key in ("Homepage", "Documentation"):
            if urls.get(key) != expected_docs_url:
                failures.extend(
                    [f"{package_name}: {key} should point to {expected_docs_url}"]
                )

    assert not failures, "public package docs URLs failed:\n" + "\n".join(failures)


def test_public_release_packages_publish_family_navigation_urls() -> None:
    workspace = _workspace_metadata()
    public_packages = set(workspace["public_release_packages"])

    failures: list[str] = []
    for package_name in sorted(public_packages):
        urls = _project_table(_package_path(package_name) / "pyproject.toml").get(
            "urls", {}
        )
        if package_name in CANONICAL_PACKAGES:
            if urls.get("PackageMap") != PACKAGE_MAP_URL:
                failures.append(
                    f"{package_name}: PackageMap should point to the shared package map"
                )
            if urls.get("CompatibilityGuide") != COMPATIBILITY_GUIDE_URL:
                failures.append(
                    f"{package_name}: CompatibilityGuide should point to the shared migration guide"
                )
        else:
            if urls.get("MigrationGuide") != COMPATIBILITY_GUIDE_URL:
                failures.append(
                    f"{package_name}: MigrationGuide should point to the shared migration guide"
                )
            if urls.get("LegacyNameMap") != LEGACY_NAME_MAP_URL:
                failures.append(
                    f"{package_name}: LegacyNameMap should point to the shared legacy name map"
                )
    assert not failures, "public package family navigation URLs failed:\n" + "\n".join(
        failures
    )


def test_public_release_packages_have_authors_maintainers_and_keywords() -> None:
    workspace = _workspace_metadata()
    public_packages = set(workspace["public_release_packages"])

    failures: list[str] = []
    for package_name in sorted(public_packages):
        project = _project_table(_package_path(package_name) / "pyproject.toml")
        authors = project.get("authors", [])
        maintainers = project.get("maintainers", [])
        keywords = project.get("keywords", [])
        description = str(project.get("description", ""))

        if not authors:
            failures.append(f"{package_name}: missing authors")
        if not maintainers:
            failures.append(f"{package_name}: missing maintainers")
        if not description or "bijux" not in description.lower():
            failures.append(f"{package_name}: description should mention bijux")
        if len(keywords) < 4:
            failures.append(f"{package_name}: add more searchable keywords")
        if not any("bijux" in str(keyword).lower() for keyword in keywords):
            failures.append(f"{package_name}: keywords should include bijux")
        for group_name, group in (("authors", authors), ("maintainers", maintainers)):
            for entry in group:
                email = str(entry.get("email", ""))
                if not email.endswith("@bijux.io"):
                    failures.append(
                        f"{package_name}: {group_name} should use @bijux.io emails"
                    )
    assert not failures, "public package people/keyword metadata failed:\n" + "\n".join(
        failures
    )


def test_public_release_package_readmes_link_changelog_and_entrypoint() -> None:
    workspace = _workspace_metadata()
    public_packages = set(workspace["public_release_packages"])

    missing: list[str] = []
    for package_name in sorted(public_packages):
        readme = (_package_path(package_name) / "README.md").read_text(encoding="utf-8")
        if "## Read Next" not in readme and "## Read this next" not in readme:
            missing.append(f"{package_name}: missing read-next section")
        if CHANGELOG_URL_PREFIX + f"packages/{package_name}/CHANGELOG.md" not in readme:
            missing.append(f"{package_name}: missing changelog URL")
        if package_name in COMPATIBILITY_PACKAGES:
            if "## Install" not in readme:
                missing.append(f"{package_name}: missing install section")
            if "## Identity Map" not in readme or "## Verify A Consumer" not in readme:
                missing.append(
                    f"{package_name}: missing identity map or consumer verification section"
                )
        elif "## Primary entrypoint" not in readme:
            missing.append(f"{package_name}: missing 'Primary entrypoint' section")
    assert not missing, "public package README contract failed:\n" + "\n".join(missing)


def test_public_release_package_readmes_publish_badges_and_absolute_links() -> None:
    workspace = _workspace_metadata()
    public_packages = set(workspace["public_release_packages"])

    failures: list[str] = []
    for package_name in sorted(public_packages):
        readme = (_package_path(package_name) / "README.md").read_text(encoding="utf-8")
        distribution_name = _distribution_name(package_name)
        if readme.count(README_BADGE_MARKER) < EXPECTED_BADGE_COUNT:
            failures.append(
                f"{package_name}: expected at least {EXPECTED_BADGE_COUNT} badges"
            )
        if "https://pypi.org/project/bijux-canon-runtime/" not in readme:
            failures.append(
                f"{package_name}: README should advertise the canonical package family"
            )
        if (
            "https://bijux.io/bijux-canon/08-compat-packages/migration/migration-guidance/"
            not in readme
        ):
            failures.append(
                f"{package_name}: README should link the shared migration guide"
            )
        ghcr_url = (
            "https://github.com/bijux/bijux-canon/pkgs/container/"
            f"bijux-canon%2F{distribution_name}"
        )
        if ghcr_url not in readme:
            failures.append(f"{package_name}: README should link its GHCR package page")
        if "](docs/" in readme or "](src/" in readme or "](tests)" in readme:
            failures.append(
                f"{package_name}: README should avoid PyPI-broken relative links"
            )
    assert not failures, (
        "public package README badge/link contract failed:\n" + "\n".join(failures)
    )


def test_canonical_package_readmes_publish_legacy_continuity() -> None:
    failures: list[str] = []
    for package_name, expectation in CANONICAL_PACKAGES.items():
        readme = (_package_path(package_name) / "README.md").read_text(encoding="utf-8")
        compatibility_packages = expectation["compatibility_packages"]
        retired_repos = expectation["retired_repos"]

        if (
            "## Legacy Continuity" not in readme
            and "## Package Continuity" not in readme
        ):
            failures.append(f"{package_name}: missing package continuity section")
        for compatibility_package in compatibility_packages:
            if f"https://pypi.org/project/{compatibility_package}/" not in readme:
                failures.append(
                    f"{package_name}: missing compatibility package link for {compatibility_package}"
                )
        for retired_repo in retired_repos:
            if retired_repo not in readme:
                failures.append(
                    f"{package_name}: missing retired repository guidance for {retired_repo}"
                )
    assert not failures, "canonical package continuity failed:\n" + "\n".join(failures)


def test_compatibility_packages_preserve_legacy_publication_contract() -> None:
    failures: list[str] = []
    for package_name, expectation in COMPATIBILITY_PACKAGES.items():
        package_root = _package_path(package_name)
        pyproject_path = package_root / "pyproject.toml"
        project = _project_table(pyproject_path)
        tool = tomllib.loads(pyproject_path.read_text(encoding="utf-8"))["tool"]
        readme = (package_root / "README.md").read_text(encoding="utf-8")
        overview = (package_root / "overview.md").read_text(encoding="utf-8")
        build_hook = (package_root / "hatch_build.py").read_text(encoding="utf-8")

        distribution = expectation["distribution"]
        canonical = expectation["canonical"]
        canonical_import = canonical.replace("-", "_")
        script = expectation["script"]
        semantics_heading = expectation["semantics_heading"]
        retired_repo = expectation["retired_repo"]

        description = str(project.get("description", ""))
        if project.get("name") != distribution:
            failures.append(
                f"{package_name}: project.name should stay {distribution!r}"
            )
        if f"{distribution} PyPI package" not in description:
            failures.append(
                f"{package_name}: description should mention the legacy PyPI package"
            )
        if canonical not in description:
            failures.append(
                f"{package_name}: description should mention canonical {canonical}"
            )
        if "Preserves installs, imports" not in description:
            failures.append(
                f"{package_name}: description should explain legacy compatibility"
            )
        if f"](../{canonical}/README.md)" not in readme:
            failures.append(
                f"{package_name}: README should link its canonical package owner"
            )
        if "## Install" not in readme:
            failures.append(f"{package_name}: README should include an install section")
        if "## Identity Map" not in readme:
            failures.append(
                f"{package_name}: README should publish the preserved identity map"
            )
        if semantics_heading not in readme:
            failures.append(
                f"{package_name}: README should explain canonical package semantics"
            )
        if f"{script} --help" not in readme:
            failures.append(
                f"{package_name}: README should document the legacy console command"
            )
        if canonical_import not in readme:
            failures.append(
                f"{package_name}: README should identify the canonical import root"
            )
        if "## Verify A Consumer" not in readme:
            failures.append(
                f"{package_name}: README should define consumer verification"
            )
        if "## Read Next" not in readme:
            failures.append(
                f"{package_name}: README should include a read-next section"
            )
        legacy_handbook = _compat_docs_url(distribution)
        if legacy_handbook not in readme:
            failures.append(
                f"{package_name}: README should link the legacy package handbook"
            )
        if legacy_handbook not in overview:
            failures.append(
                f"{package_name}: overview should link the legacy package handbook"
            )
        if retired_repo is not None and retired_repo not in readme:
            failures.append(
                f"{package_name}: README should document the retired repository"
            )
        if f"installs `{canonical}` at the same version" not in overview:
            failures.append(
                f"{package_name}: overview should explain the same-version install"
            )
        if retired_repo is not None and retired_repo not in overview:
            failures.append(
                f"{package_name}: overview should document the retired repository"
            )
        tag_pattern = tool["hatch"]["version"]["tag-pattern"]
        if tag_pattern != "^v(?P<version>.*)$":
            failures.append(f"{package_name}: unexpected tag-pattern {tag_pattern!r}")
        hook_canonical = tool["hatch"]["metadata"]["hooks"]["custom"]["canonical-name"]
        if hook_canonical != canonical:
            failures.append(f"{package_name}: canonical-name should be {canonical!r}")
        if (
            'metadata["dependencies"] = [f"{canonical_name}=={version}"]'
            not in build_hook
        ):
            failures.append(
                f"{package_name}: build hook must pin the canonical package to the same version"
            )
        scripts = project.get("scripts", {})
        if script not in scripts:
            failures.append(
                f"{package_name}: legacy console script should be declared in project.scripts"
            )

    assert not failures, "compatibility publication contract failed:\n" + "\n".join(
        failures
    )


def test_repository_docs_links_avoid_standalone_package_sites() -> None:
    failures: list[str] = []
    excluded_roots = {
        ".git",
        ".tox",
        ".venv",
        "__pycache__",
        "artifacts",
        "node_modules",
    }
    allowed_suffixes = {".md", ".toml"}

    for root, dirs, files in os.walk(REPO_ROOT, topdown=True, followlinks=False):
        dirs[:] = [entry for entry in dirs if entry not in excluded_roots]
        root_path = Path(root)
        for filename in files:
            path = root_path / filename
            if path.suffix not in allowed_suffixes:
                continue
            try:
                text = path.read_text(encoding="utf-8")
            except (OSError, UnicodeDecodeError):
                continue
            for forbidden_url in FORBIDDEN_STANDALONE_DOC_URLS:
                if forbidden_url in text:
                    failures.append(
                        f"{path.relative_to(REPO_ROOT)}: contains {forbidden_url}"
                    )

    assert not failures, "repository docs URLs failed:\n" + "\n".join(failures)
