"""Qualify Canon's existing publication commands without deploying a site."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

from bijux_canon_dev.docs import publication

REPORT = "artifacts/website-security/publication-qualification.json"


def files(root: Path) -> dict[str, str]:
    """Observe ordinary artifact bytes; aliases cannot stand in for built files."""
    result = {}
    if not root.is_dir() or root.is_symlink():
        raise ValueError("Qualification requires the actual ordinary site directory")
    for path in sorted(root.rglob("*")):
        if path.is_symlink() or not (path.is_file() or path.is_dir()):
            raise ValueError("Qualification artifact contains an alias or special file")
        if path.is_file():
            if path.stat().st_nlink != 1:
                raise ValueError("Qualification artifact contains a shared file")
            result[path.relative_to(root).as_posix()] = hashlib.sha256(
                path.read_bytes()
            ).hexdigest()
    if not result or "index.html" not in result:
        raise ValueError("Qualification requires a nonempty built site")
    return result


def locks(root: Path) -> dict[str, str]:
    output = subprocess.check_output(["git", "-C", str(root), "ls-files", "-z"])
    paths = [name.decode() for name in output.split(b"\0") if name]
    selected = [
        name
        for name in paths
        if Path(name).name in {"uv.lock", "package-lock.json", "Cargo.lock"}
        or Path(name).name.endswith(".lock")
        or Path(name).name.startswith("requirements")
    ]
    if "uv.lock" not in selected:
        raise ValueError("Canon qualification requires its tracked dependency lock")
    result = {}
    for name in selected:
        path = root / name
        if not path.is_file() or any(
            parent.is_symlink() for parent in (path, *path.parents)
        ):
            raise ValueError(
                "Qualification dependency locks must remain ordinary files"
            )
        result[name] = hashlib.sha256(path.read_bytes()).hexdigest()
    return result


def qualify(root: Path) -> dict[str, object]:
    """Build once, reverify those same bytes and preserve every tracked lock."""
    before = locks(root)
    publication.build(root)
    site = root / publication.SITE_DIR
    built = files(site)
    publication.verify(root)
    if files(site) != built:
        raise ValueError("Publication verification changed the built artifact")
    if locks(root) != before:
        raise ValueError("Publication qualification changed dependency locks")
    if subprocess.check_output(
        ["git", "-C", str(root), "status", "--porcelain", "--untracked-files=all"]
    ):
        raise ValueError(
            "Publication qualification changed tracked or untracked source"
        )
    manifest = json.loads((root / publication.MANIFEST).read_text())
    result = {
        "schema": 1,
        "producer_verification": "passed",
        "reader_verification": "pending",
        "source_revision": subprocess.check_output(
            ["git", "-C", str(root), "rev-parse", "HEAD"], text=True
        ).strip(),
        "standard_revision": (root / ".github/standards/bijux-std.sha")
        .read_text()
        .strip(),
        "documentation_revision": (root / ".github/standards/bijux-docs.sha")
        .read_text()
        .strip(),
        "site_url": publication.SITE_URL,
        "site_dir": publication.SITE_DIR,
        "dependency_locks": before,
        "site_files": built,
        "publication_manifest_sha256": hashlib.sha256(
            (root / publication.MANIFEST).read_bytes()
        ).hexdigest(),
        "publication_manifest_schema": manifest.get("schema"),
        "deployment_performed": False,
    }
    destination = root / REPORT
    if destination.is_symlink() or any(
        parent.is_symlink() for parent in destination.parents
    ):
        raise ValueError("Qualification report cannot traverse aliases")
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("x", encoding="utf-8") as stream:
        stream.write(json.dumps(result, indent=2, sort_keys=True) + "\n")
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()
    try:
        qualify(Path.cwd().resolve())
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        print(f"Canon documentation qualification rejected: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
