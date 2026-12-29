"""Select official hash-locked Linux wheels for the explicit CPU profile."""

from __future__ import annotations

import json
from pathlib import Path
import platform
import re
import sys
from urllib.parse import unquote, urlsplit

from packaging.requirements import Requirement
from packaging.utils import parse_wheel_filename
from packaging.version import Version


class CpuRuntimeError(ValueError):
    """The owned CPU wheel inventory cannot satisfy the selected runtime."""


PYTHONS = ("cp311", "cp312", "cp313", "cp314")
PLATFORMS = ("manylinux_2_28_x86_64", "manylinux_2_28_aarch64")
INDEX = "https://download.pytorch.org/whl/cpu/torch/"


def host_target() -> tuple[str, str, str]:
    """Observe the interpreter and machine that will perform the installation."""
    machine = platform.machine().lower()
    if machine == "arm64":
        machine = "aarch64"
    return sys.platform, machine, f"cp{sys.version_info.major}{sys.version_info.minor}"


def torch_requirement(root: Path, requirement: str) -> str:
    """Bind the CPU profile without changing other platforms or generic Torch."""
    system, machine, python = host_target()
    if system != "linux" or machine not in {"x86_64", "aarch64"}:
        return requirement
    path = root / "configs/runtime/pytorch-cpu.json"
    if path.is_symlink() or not path.is_file() or path.stat().st_size > 65536:
        raise CpuRuntimeError("CPU runtime requires its ordinary bounded wheel lock")
    try:
        lock = json.loads(path.read_bytes())
        if (
            not isinstance(lock, dict)
            or set(lock) != {"schema", "version", "source_index", "wheels"}
            or type(lock["schema"]) is not int
            or lock["schema"] != 1
            or lock["source_index"] != INDEX
            or not isinstance(lock["version"], str)
        ):
            raise ValueError("invalid lock envelope")
        version = Version(lock["version"])
        if version.local != "cpu":
            raise ValueError("CPU version required")
        wheels = lock["wheels"]
        expected = {f"{py}-{target}" for py in PYTHONS for target in PLATFORMS}
        if not isinstance(wheels, dict) or set(wheels) != expected:
            raise ValueError("complete supported CPU wheel population required")
        for key, url in wheels.items():
            if not isinstance(url, str):
                raise ValueError("wheel URL required")
            parsed = urlsplit(url)
            filename = unquote(parsed.path.rsplit("/", 1)[-1])
            name, wheel_version, _build, tags = parse_wheel_filename(filename)
            py, target = key.split("-", 1)
            if (
                parsed.scheme != "https"
                or parsed.netloc
                not in {"download.pytorch.org", "download-r2.pytorch.org"}
                or parsed.query
                or unquote(parsed.path) != "/whl/cpu/" + filename
                or re.fullmatch(r"sha256=[0-9a-f]{64}", parsed.fragment) is None
                or name != "torch"
                or wheel_version != version
                or {str(tag) for tag in tags} != {f"{py}-{py}-{target}"}
            ):
                raise ValueError("CPU wheel identity, platform or hash mismatch")
        selected = wheels[f"{python}-manylinux_2_28_{machine}"]
        original = Requirement(requirement)
        if (
            original.name != "torch"
            or original.url
            or version not in original.specifier
        ):
            raise ValueError("CPU wheel does not satisfy declared Torch requirement")
        marker = f" ; {original.marker}" if original.marker is not None else ""
        return f"torch @ {selected}{marker}"
    except (KeyError, TypeError, ValueError) as error:
        raise CpuRuntimeError(
            "CPU runtime wheel lock is incompatible: " + str(error)
        ) from error
