"""Keep explicit CPU acquisition separate from generic and platform defaults."""

from __future__ import annotations

import json
from pathlib import Path
from urllib.parse import unquote

from packaging.requirements import Requirement
import pytest

from bijux_canon_dev.release import cpu_runtime
from bijux_canon_dev.release.workspace_install import resolve_workspace_install

ROOT = Path(__file__).resolve().parents[3]
LOCK = ROOT / "configs/runtime/pytorch-cpu.json"


@pytest.mark.parametrize("python", cpu_runtime.PYTHONS)
@pytest.mark.parametrize("machine", ("x86_64", "aarch64"))
def test_locked_cpu_selection_binds_real_wheel_abi_platform_and_hash(
    monkeypatch: pytest.MonkeyPatch, python: str, machine: str
) -> None:
    monkeypatch.setattr(cpu_runtime, "host_target", lambda: ("linux", machine, python))
    selected = Requirement(cpu_runtime.torch_requirement(ROOT, "torch>=2.7,<3.0"))
    lock = json.loads(LOCK.read_text())
    assert selected.url == lock["wheels"][f"{python}-manylinux_2_28_{machine}"]
    assert f"2.16.0+cpu-{python}-{python}-manylinux_2_28_{machine}" in unquote(
        selected.url or ""
    )
    assert "#sha256=" in (selected.url or "")


@pytest.mark.parametrize("system", ("darwin", "win32"))
def test_other_platforms_preserve_existing_acquisition_without_lock(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, system: str
) -> None:
    monkeypatch.setattr(cpu_runtime, "host_target", lambda: (system, "arm64", "cp311"))
    assert (
        cpu_runtime.torch_requirement(tmp_path, "torch>=2.7,<3.0") == "torch>=2.7,<3.0"
    )


def test_runtime_cpu_extra_selects_only_torch_and_preserves_workspace_peers(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(
        cpu_runtime, "host_target", lambda: ("linux", "x86_64", "cp311")
    )
    base = resolve_workspace_install(
        ROOT, ROOT / "packages/bijux-canon-runtime", ("dev",)
    )
    cpu = resolve_workspace_install(
        ROOT, ROOT / "packages/bijux-canon-runtime", ("dev", "local-cpu")
    )
    assert cpu.local_paths == base.local_paths
    torch = [
        Requirement(value)
        for value in cpu.external_requirements
        if Requirement(value).name == "torch"
    ]
    assert len(torch) == 1 and torch[0].url is not None
    assert "pytest" in {Requirement(value).name for value in cpu.external_requirements}


def test_generic_runtime_extra_never_selects_cpu_lock(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    def unavailable() -> tuple[str, str, str]:
        raise AssertionError("generic installation must not select CPU acquisition")

    monkeypatch.setattr(cpu_runtime, "host_target", unavailable)
    plan = resolve_workspace_install(
        ROOT, ROOT / "packages/bijux-canon-runtime", ("dev", "api")
    )
    assert not any(
        "download.pytorch.org" in value for value in plan.external_requirements
    )


@pytest.mark.parametrize(
    "damage", ("platform", "abi", "hash", "host", "version", "missing")
)
def test_cpu_inventory_mismatch_refuses_before_installation(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, damage: str
) -> None:
    monkeypatch.setattr(
        cpu_runtime, "host_target", lambda: ("linux", "x86_64", "cp311")
    )
    lock = json.loads(LOCK.read_text())
    key = "cp311-manylinux_2_28_x86_64"
    value = lock["wheels"][key]
    if damage == "platform":
        lock["wheels"][key] = lock["wheels"]["cp311-manylinux_2_28_aarch64"]
    elif damage == "abi":
        lock["wheels"][key] = value.replace("cp311-cp311", "cp312-cp312")
    elif damage == "hash":
        lock["wheels"][key] = value.split("#")[0]
    elif damage == "host":
        lock["wheels"][key] = value.replace("download-r2.pytorch.org", "example.org")
    elif damage == "version":
        lock["version"] = "2.15.0+cpu"
    else:
        del lock["wheels"][key]
    destination = tmp_path / "configs/runtime/pytorch-cpu.json"
    destination.parent.mkdir(parents=True)
    destination.write_text(json.dumps(lock))
    with pytest.raises(cpu_runtime.CpuRuntimeError, match="incompatible"):
        cpu_runtime.torch_requirement(tmp_path, "torch>=2.7,<3.0")


def test_unsupported_interpreter_and_declared_version_conflict_refuse(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(
        cpu_runtime, "host_target", lambda: ("linux", "x86_64", "cp315")
    )
    with pytest.raises(cpu_runtime.CpuRuntimeError, match="incompatible"):
        cpu_runtime.torch_requirement(ROOT, "torch>=2.7,<3.0")
    monkeypatch.setattr(
        cpu_runtime, "host_target", lambda: ("linux", "x86_64", "cp311")
    )
    with pytest.raises(cpu_runtime.CpuRuntimeError, match="does not satisfy"):
        cpu_runtime.torch_requirement(ROOT, "torch<2.16")
