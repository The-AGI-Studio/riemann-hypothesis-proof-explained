"""Colab cell 1 of 3. Define the pinned inputs, admission and runner utilities."""

import hashlib
import importlib.util
import json
import os
import platform
import re
import shutil
import signal
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener

CON_RON_COMMIT = "3f22699b8fd370f97fa9a784f7df7c5decf8e100"
CON_RON_LOCK_SHA256 = "a19397f28ed3c9f03477d3923f0239ca7b33cc637627434ecaf4363c4473cfb9"
COMPACT_COMMIT = "72fead102f663d5c7a407964a13dc0cf9d977207"
MATHLIB_COMMIT = "56a005855ea17e0b0958f73ec801ae140b0a1679"
LEAN_COMMIT = "eb6cafb7290e8bd5f2937522d8d804f58f02bafc"
RUST_VERSION = "1.96.0"
RUSTUP_BINARY_SHA256 = {
    "x86_64": "4acc9acc76d5079515b46346a485974457b5a79893cfb01112423c89aeb5aa10",
    "aarch64": "9732d6c5e2a098d3521fca8145d826ae0aaa067ef2385ead08e6feac88fa5792",
}
THEOREM = "theorem riemannHypothesis : RiemannHypothesis := New.zeta_zeros_on_line New.grh"
DEFINITION = (
    "def RiemannHypothesis : Prop :=\n"
    "  ∀ (s : ℂ) (_ : riemannZeta s = 0) (_ : ¬∃ n : ℕ, s = -2 * (n + 1)) "
    "(_ : s ≠ 1), s.re = 1 / 2"
)
CHALLENGE_TARGETS = {
    "riemannHypothesis", "riemannZeta_eq_zero_re", "LFunction_ne_zero_of_half_lt_re",
    "LFunction_eq_zero_re", "LFunction_eq_zero_re_of_isPrimitive",
}
EXPECTED_AXIOMS = ["Classical.choice", "Quot.sound", "propext"]
MIT = "https://math.mit.edu/~drew/shortgrh/"
EXPORTS = {
    "solution": {
        "url": MIT + "compact-solution.ndjson.zst",
        "packed_size": 664_051_500,
        "packed_sha256": "d558294b0c2c659b76118cc8af8aa24c42464a22e1c0180440fa46997a4518c3",
        "decoded_size": 5_172_274_528,
        "decoded_sha256": "ab7b4223b9bd748a1aa68bdb63afb6d6264121fc834aadba7ba3d3796c32115b",
    },
    "challenge": {
        "url": MIT + "challenge.ndjson.zst",
        "packed_size": 46_679_352,
        "packed_sha256": "ddc9f046c1f4f60954fad7e903075016488385fdccd3f571495a6250b7a15a05",
        "decoded_size": 354_827_875,
        "decoded_sha256": "20eb99a04b40f6afe1b44931e7ee82b15208542517dc588ace9634acffc41694",
    },
}
GIB = 1024**3
MIN_RAM = 8 * GIB
MIN_SCRATCH = sum(item["packed_size"] + item["decoded_size"] for item in EXPORTS.values()) + 3 * GIB
WORK = Path("/content/riemann-compact-replay")
FIXTURE_URL = (
    "https://raw.githubusercontent.com/leanprover/lean4export/"
    "15f6055e299ad5b89345e533cc2192f4cc00f659/examples/Nat.add_succ.ndjson"
)
FIXTURE_SHA256 = "4ef6d64908b3b120c23fb383eea6a56b059efc51c87b01b39d1427e4e39bf49b"
BLOCK_BYTES = 1024 * 1024


class ReplayStop(RuntimeError):
    """An observed condition preventing an unqualified replay pass."""


def utc_now():
    return datetime.now(timezone.utc).isoformat()


def file_identity(path):
    with path.open("rb") as stream:
        return {"bytes": path.stat().st_size, "sha256": hashlib.file_digest(stream, "sha256").hexdigest()}


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, request, response, code, message, headers, newurl):
        raise ReplayStop(f"Unexpected redirect from {urlsplit(request.full_url).hostname} (HTTP {code})")


def write_and_hash(stream, destination, limit):
    hashed = hashlib.sha256()
    size = 0
    with destination.open("xb") as saved:
        while chunk := stream.read(BLOCK_BYTES):
            size += len(chunk)
            if size > limit:
                raise ReplayStop(f"Byte limit exceeded for {destination.name}")
            hashed.update(chunk)
            saved.write(chunk)
    return {"bytes": size, "sha256": hashed.hexdigest()}


def enforce_identity(identity, name, digest, size=None):
    if identity["sha256"] != digest or (size is not None and identity["bytes"] != size):
        raise ReplayStop(f"Bytes or SHA-256 differ for {name}. Observed {identity}")
    return identity


def download(url, target, digest, max_bytes, size=None):
    if urlsplit(url).scheme != "https":
        raise ReplayStop("HTTPS is required")
    partial = target.with_name(target.name + ".partial")
    if target.exists() or partial.exists():
        raise ReplayStop(f"Destination already exists for {target.name}")
    req = Request(url, headers={"Accept-Encoding": "identity", "User-Agent": "RH-compact-check/1.0"})
    opener = build_opener(NoRedirect())
    try:
        with opener.open(req, timeout=90) as source:
            if source.status != 200:
                raise ReplayStop(f"Unexpected HTTP status {source.status} for {target.name}")
            identity = write_and_hash(source, partial, max_bytes)
        enforce_identity(identity, target.name, digest, size)
        partial.rename(target)
        return identity
    except HTTPError as error:
        raise ReplayStop(f"HTTP {error.code} for {target.name}") from error
    finally:
        partial.unlink(missing_ok=True)


def command(log, name, argv, work, timeout, env=None, measure=False):
    out = work / "logs" / f"{name}.stdout.txt"
    err = work / "logs" / f"{name}.stderr.txt"
    timed = work / "logs" / f"{name}.time.txt"
    args = [str(arg) for arg in argv]
    launch = args
    if measure:
        launch = ["/usr/bin/time", "-v", "-o", str(timed), "--", *args]
    record = {"label": name, "argv": args, "cwd": str(work), "started_at_utc": utc_now(),
              "stdout_file": out.name, "stderr_file": err.name, "exit_status": None}
    if measure:
        record["resource_log_file"] = timed.name
    log.append(record)
    start = time.monotonic()
    try:
        with out.open("xb") as stdout, err.open("xb") as stderr:
            child = subprocess.Popen(launch, cwd=work, env=env, stdout=stdout, stderr=stderr,
                                     start_new_session=True)
            try:
                record["exit_status"] = child.wait(timeout=timeout)
            except (subprocess.TimeoutExpired, KeyboardInterrupt):
                if child.poll() is None:
                    try:
                        os.killpg(child.pid, signal.SIGKILL)
                    except ProcessLookupError:
                        pass
                    child.wait()
                record["exit_status"] = child.returncode
                raise
    finally:
        record["elapsed_seconds"] = round(time.monotonic() - start, 3)
        for stream, label in ((out, "stdout"), (err, "stderr"), (timed, "resource_log")):
            if stream.is_file():
                record[label] = file_identity(stream)
    return record


def read_output(work, record, channel):
    return (work / "logs" / record[f"{channel}_file"]).read_text(encoding="utf-8", errors="replace")


def require_ok(record):
    if record["exit_status"] != 0:
        raise ReplayStop(f'{record["label"]} exited {record["exit_status"]}')


def runtime_capacity(content):
    memory = {}
    for line in Path("/proc/meminfo").read_text().splitlines():
        key, _, data = line.partition(":")
        if key in {"MemTotal", "MemAvailable"}:
            memory[key] = int(data.split()[0]) * 1024
    view = {"kernel": platform.release(), "machine": platform.machine(), "python": platform.python_version(),
            "cpu_threads_visible": len(os.sched_getaffinity(0)), "timed_at_utc": utc_now(),
            "host_ram_bytes": memory["MemTotal"], "host_available_ram_bytes": memory["MemAvailable"],
            "scratch_free_bytes": shutil.disk_usage(content).free, "gpu_device_visible": Path("/dev/nvidia0").exists()}
    with Path("/proc/cpuinfo").open() as cpuinfo:
        for line in cpuinfo:
            if line.startswith("model name"):
                view["cpu_model"] = line.partition(":")[2].strip()
                break
    for cap_path, used_path in (
        ("/sys/fs/cgroup/memory.max", "/sys/fs/cgroup/memory.current"),
        ("/sys/fs/cgroup/memory/memory.limit_in_bytes", "/sys/fs/cgroup/memory/memory.usage_in_bytes"),
    ):
        cap_file, used_file = Path(cap_path), Path(used_path)
        if cap_file.is_file() and used_file.is_file():
            cap = cap_file.read_text().strip()
            if cap.isdecimal() and int(cap) < 2**60:
                view["cgroup_limit_bytes"] = int(cap)
                view["cgroup_used_bytes"] = int(used_file.read_text().strip())
                break
    available = view["host_available_ram_bytes"]
    if "cgroup_limit_bytes" in view:
        available = min(available, view["cgroup_limit_bytes"] - view["cgroup_used_bytes"])
    view["effective_available_ram_bytes"] = available
    return view


def require_capacity(view, scratch_floor):
    if view["gpu_device_visible"]:
        raise ReplayStop("GPU device visible. This run requires CPU only.")
    if view["effective_available_ram_bytes"] < MIN_RAM or view["scratch_free_bytes"] < scratch_floor:
        raise ReplayStop(f"Insufficient runtime headroom. Minimum available RAM {MIN_RAM} bytes. "
                         f"Minimum free scratch at this stage {scratch_floor} bytes.")


def comparison_evidence(record, stdout, expected, solution_label, *, kind="theorem"):
    if record["exit_status"] != 0:
        raise ReplayStop(f'Verified comparison exited {record["exit_status"]}')
    summary = re.findall(
        r"^con-ron: accepted ([1-9]\d*) declarations, ([1-9]\d*) axioms justified by the solution "
        + re.escape(solution_label) + r" \(([1-9]\d*) declarations accepted\) \(--verified\)$",
        stdout, re.MULTILINE,
    )
    targets = re.findall(r"^con-ron: " + re.escape(kind) + r" (\S+) justified by the solution$",
                         stdout, re.MULTILINE)
    if (len(summary) != 1 or int(summary[0][1]) != len(expected)
            or len(targets) != len(expected) or set(targets) != expected):
        raise ReplayStop("Verified comparison summary or justified theorem names differ")
    return {"verified": True, "justified": sorted(targets), "challenge_declarations": int(summary[0][0]),
            "solution_declarations": int(summary[0][2])}


print("CELL_01_READY")
