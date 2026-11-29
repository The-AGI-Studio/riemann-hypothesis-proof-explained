"""Colab cell 3 of 3. Build the independent checker, check data and save evidence."""

import zipfile


def build_checker(work, receipt):
    commands = receipt["commands"]
    source = work / "con-ron"
    source.mkdir()
    env = dict(os.environ, GIT_TERMINAL_PROMPT="0", GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL="/dev/null")
    repo = "https://github.com/leanprover/con-ron.git"
    for label, args in (
        ("git-init", ["git", "init", str(source)]),
        ("git-fetch", ["git", "-C", str(source), "fetch", "--depth=1", "--no-tags", repo, CON_RON_COMMIT]),
        ("git-checkout", ["git", "-C", str(source), "checkout", "--detach", "FETCH_HEAD"]),
        ("git-head", ["git", "-C", str(source), "rev-parse", "HEAD"]),
        ("git-status", ["git", "-C", str(source), "status", "--porcelain"]),
    ):
        record = command(commands, label, args, work, 180, env)
        require_ok(record)
        observed = read_output(work, record, "stdout").strip()
        if label == "git-head" and observed != CON_RON_COMMIT:
            raise ReplayStop("Checked-out checker commit differs")
        if label == "git-status" and observed:
            raise ReplayStop("Checker source checkout is dirty before the build")
    lock = source / "Cargo.lock"
    receipt["checker"]["cargo_lock"] = enforce_identity(file_identity(lock), lock.name, CON_RON_LOCK_SHA256)

    # The toolchain lives only in task scratch. Its installer is hash-pinned.
    host = platform.machine()
    if host not in RUSTUP_BINARY_SHA256:
        raise ReplayStop(f"No pinned Rust installer for architecture {host}")
    target = f"{host}-unknown-linux-gnu"
    rustup = work / "rustup-init"
    url = f"https://static.rust-lang.org/rustup/archive/1.29.0/{target}/rustup-init"
    receipt["checker"]["rustup_installer"] = {
        "url": url, **download(url, rustup, RUSTUP_BINARY_SHA256[host], 24 * 1024**2),
    }
    rustup.chmod(0o700)
    env.update(CARGO_HOME=str(work / "cargo-home"), RUSTUP_HOME=str(work / "rustup-home"),
               RUSTUP_TOOLCHAIN=f"{RUST_VERSION}-{target}", CARGO_TARGET_DIR=str(work / "target"))
    for inherited in ("RUSTC", "RUSTFLAGS", "RUSTC_WRAPPER", "RUSTC_WORKSPACE_WRAPPER", "CARGO_ENCODED_RUSTFLAGS",
                      "RUSTUP_DIST_SERVER", "RUSTUP_UPDATE_ROOT"):
        env.pop(inherited, None)
    install = command(commands, "rust-toolchain",
                      [rustup, "-y", "--no-modify-path", "--profile", "minimal",
                       "--default-host", target, "--default-toolchain", RUST_VERSION], work, 420, env)
    require_ok(install)
    rust_bin = work / "cargo-home" / "bin"
    env["PATH"] = str(rust_bin) + os.pathsep + env["PATH"]
    for executable in ("rustc", "cargo"):
        record = command(commands, f"{executable}-version", [rust_bin / executable, "--version", "--verbose"], work, 30, env)
        require_ok(record)
        value = read_output(work, record, "stdout").strip()
        if not value.startswith(f"{executable} {RUST_VERSION} "):
            raise ReplayStop(f"Unexpected {executable} version")
        receipt["checker"][executable] = value
    build = command(commands, "cargo-build",
                    [rust_bin / "cargo", "build", "--manifest-path", source / "Cargo.toml",
                     "--locked", "--release", "-p", "con-ron", "--bin", "con-ron", "--jobs", "2"],
                    work, 900, env, measure=True)
    require_ok(build)
    enforce_identity(file_identity(lock), lock.name, CON_RON_LOCK_SHA256)
    checker = work / "target" / "release" / "con-ron"
    receipt["checker"]["binary"] = file_identity(checker)
    help_log = command(commands, "checker-help", [checker, "--help"], work, 30)
    require_ok(help_log)
    usage = read_output(work, help_log, "stdout") + read_output(work, help_log, "stderr")
    if not all(flag in usage for flag in ("--compare", "--verified", "--jobs")):
        raise ReplayStop("Pinned build did not advertise the required checker options")
    return checker


def run_checker_controls(work, receipt, checker):
    fixture = work / "fixture-solution.ndjson"
    receipt["checker_fixture"] = {
        "source": FIXTURE_URL, **download(FIXTURE_URL, fixture, FIXTURE_SHA256, 32_437, 32_437),
    }
    data = fixture.read_bytes()
    prefix, separator, last_row = data.rstrip(b"\n").rpartition(b"\n")
    declaration = json.loads(last_row)["thm"][0]
    if not separator or declaration["name"] != 102 or declaration["type"] != 428 or declaration["value"] != 433:
        raise ReplayStop("Pinned fixture did not expose the expected final theorem record")
    challenge = work / "fixture-challenge.ndjson"
    mismatch = work / "fixture-mismatched-challenge.ndjson"
    fixture_pins = (
        (challenge, 428, 32_430, "593fc1d4687cba37bb8e0409353aabe9b9accab54cdfa00f61062deec7a10158"),
        (mismatch, 0, 32_428, "766857c491a6f27cd430ae24993df93561c8044f5d5d9e60f234c303a66d43b6"),
    )
    for challenge_path, type_index, size, digest in fixture_pins:
        axiom = {"isUnsafe": False, "levelParams": [], "name": 102, "type": type_index}
        row = json.dumps({"axiom": axiom}, sort_keys=True, separators=(",", ":")).encode("utf-8")
        challenge_path.write_bytes(prefix + b"\n" + row + b"\n")
        receipt["checker_fixture"][challenge_path.name] = enforce_identity(
            file_identity(challenge_path), challenge_path.name, digest, size,
        )

    args = [checker, "--verified", "--jobs=1", "--compare", "--"]
    good = command(receipt["commands"], "control-valid", [*args, challenge.name, fixture.name], work, 90)
    good_stdout = read_output(work, good, "stdout")
    receipt["checker_fixture"]["valid_result"] = comparison_evidence(
        good, good_stdout, {"Nat.add_succ"}, fixture.name, kind="axiom",
    )
    bad = command(receipt["commands"], "control-invalid", [*args, mismatch.name, fixture.name], work, 90)
    bad_text = read_output(work, bad, "stdout") + read_output(work, bad, "stderr")
    if bad["exit_status"] != 1 or not all(fragment in bad_text.lower() for fragment in (
        "rejected", "axiom nat.add_succ is not justified by the solution", "nat.add_succ has another type",
    )):
        raise ReplayStop("Statement-mismatch fixture did not produce the expected semantic rejection with exit 1")
    receipt["checker_fixture"]["semantic_rejection"] = True


def zstd_decoder():
    zstd = shutil.which("zstd")
    if zstd:
        return ("command", zstd)
    if importlib.util.find_spec("zstandard") is not None:
        return ("python", "zstandard")
    raise ReplayStop("Runtime has neither a zstd executable nor the zstandard Python module")


def decode_pinned(packed, decoded, pin, decoder, work, receipt):
    limit = pin["decoded_size"]
    partial = decoded.with_name(decoded.name + ".partial")
    if decoded.exists() or partial.exists():
        raise ReplayStop(f"Destination already exists for {decoded.name}")
    try:
        if decoder[0] == "command":
            log_path = work / "logs" / f"{decoded.stem}-decode.stderr.txt"
            with log_path.open("xb") as stderr, subprocess.Popen(
                [decoder[1], "-q", "-d", "-c", "--", str(packed)], stdout=subprocess.PIPE, stderr=stderr,
                start_new_session=True,
            ) as process:
                try:
                    identity = write_and_hash(process.stdout, partial, limit)
                    if process.wait(timeout=30) != 0:
                        raise ReplayStop(f"zstd failed for {packed.name}")
                finally:
                    if process.poll() is None:
                        process.kill()
                        process.wait()
        else:
            import zstandard

            receipt["zstandard_version"] = zstandard.__version__
            with packed.open("rb") as compressed:
                with zstandard.ZstdDecompressor().stream_reader(compressed, read_across_frames=True) as stream:
                    identity = write_and_hash(stream, partial, limit)
        enforce_identity(identity, decoded.name, pin["decoded_sha256"], limit)
        partial.rename(decoded)
        return identity
    finally:
        partial.unlink(missing_ok=True)


def print_checker_logs(work, receipt):
    for record in receipt["commands"]:
        if record["label"] not in {"control-valid", "control-invalid", "proof-comparison"}:
            continue
        for channel in ("stdout", "stderr", "resource_log"):
            if record.get(channel):
                print(f'--- {record["label"]} {channel} ---')
                print(read_output(work, record, channel), end="\n")


def pasted_cell_identities():
    """Capture the most recent executed source for each cell, if IPython exposes it."""
    patterns = {
        "CELL-01-REPLAY-SETUP.py": r"^def comparison_evidence\(",
        "CELL-02-AXIOM-AUDIT.py": r"^def audit_axioms\(",
        "CELL-03-RUN-AND-SAVE.py": r"^def run_private_replay\(",
    }
    try:
        history = get_ipython().history_manager.input_hist_raw
    except (NameError, AttributeError):
        return {}
    observed = {}
    for name, pattern in patterns.items():
        source = next((code for code in reversed(history) if re.search(pattern, code, re.MULTILINE)), None)
        if source is not None:
            normalized = source.replace("\r\n", "\n").rstrip("\n") + "\n"
            observed[name] = hashlib.sha256(normalized.encode("utf-8")).hexdigest()
    return observed


def save_receipt(work, receipt):
    receipt["finished_at_utc"] = utc_now()
    receipt_path = work / "replay-receipt.json"
    raw = json.dumps(receipt, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    receipt_path.write_bytes(raw)
    digest = file_identity(receipt_path)["sha256"]
    digest_path = work / "replay-receipt.sha256"
    digest_path.write_text(f"{digest}  replay-receipt.json\n", encoding="ascii")
    archive = work / "replay-evidence.zip"
    with zipfile.ZipFile(archive, "x", compression=zipfile.ZIP_DEFLATED) as zipped:
        for path in [receipt_path, digest_path, *sorted((work / "logs").glob("*.txt"))]:
            zipped.write(path, str(path.relative_to(work)))
    print_checker_logs(work, receipt)
    print(f"REPLAY_RESULT_JSON {raw.decode('utf-8')}")
    print(f"REPLAY_RESULT_SHA256 {digest}")
    print(f'REPLAY_EVIDENCE_ZIP_SHA256 {file_identity(archive)["sha256"]}')
    print(f"REPLAY_EVIDENCE_ZIP {archive}")


def run_private_replay():
    if platform.system() != "Linux" or importlib.util.find_spec("google.colab") is None:
        raise ReplayStop("This cell must run in a Linux Colab notebook")
    if not callable(axiom_audit_controls) or not callable(audit_axioms):
        raise ReplayStop("Load the axiom audit cell first")
    if input("After confirming the intended restricted notebook and CPU allocation, type PRIVATE CPU: ").strip() != "PRIVATE CPU":
        raise ReplayStop("Operator did not confirm the intended private CPU notebook")
    allocation = input("Enter the displayed CPU allocation, balance and rate, or blank if unavailable: ").strip()
    if len(allocation) > 160 or any(ord(char) < 32 for char in allocation):
        raise ReplayStop("Provide only short allocation, balance and rate metadata")
    # Exclusive directory creation stops an accidental duplicate run within the same VM.
    WORK.mkdir(exist_ok=False)
    (WORK / "logs").mkdir()
    receipt = {
        "status": "NO_VERDICT", "stage": "admission", "started_at_utc": utc_now(),
        "runner": {"version": "riemann-compact-colab-1", "executed_cell_sha256_lf": pasted_cell_identities()},
        "operator_confirmed_private_cpu": True, "provider_start_observation": allocation or None,
        "source": {"compact_commit": COMPACT_COMMIT, "mathlib_commit": MATHLIB_COMMIT,
                   "lean_version": "4.35.0", "lean_commit": LEAN_COMMIT},
        "theorem_source": THEOREM, "mathlib_definition_source": DEFINITION,
        "checker": {"name": "con-ron", "source_commit": CON_RON_COMMIT},
        "commands": [], "input_pins": EXPORTS, "measured_inputs": {},
        "proof_comparison": None, "actual_axiom_closure": None,
    }
    try:
        receipt["runtime_at_start"] = runtime_capacity(WORK)
        require_capacity(receipt["runtime_at_start"], MIN_SCRATCH)
        if not Path("/usr/bin/time").is_file() or not all(shutil.which(tool) for tool in ("git", "cc")):
            raise ReplayStop("The admitted runtime needs GNU time, Git and a C compiler")
        decoder = zstd_decoder()
        receipt["decoder"] = list(decoder)
        receipt["stage"] = "checker_build_and_controls"
        print("Building the pinned independent checker and running the small controls", flush=True)
        checker = build_checker(WORK, receipt)
        run_checker_controls(WORK, receipt, checker)
        receipt["axiom_audit_controls"] = axiom_audit_controls()

        receipt["stage"] = "input_validation"
        receipt["runtime_before_exports"] = runtime_capacity(WORK)
        require_capacity(receipt["runtime_before_exports"], MIN_SCRATCH)
        print("Validating the two pinned exports", flush=True)
        # Both compressed inputs pass identity checks before either file is decoded.
        for name, pin in EXPORTS.items():
            packed = WORK / f"{name}.ndjson.zst"
            receipt["measured_inputs"][name] = {
                "compressed": download(pin["url"], packed, pin["packed_sha256"], pin["packed_size"],
                                       pin["packed_size"]),
            }
        for name, pin in EXPORTS.items():
            packed = WORK / f"{name}.ndjson.zst"
            decoded = WORK / f"{name}.ndjson"
            receipt["measured_inputs"][name]["decoded"] = decode_pinned(packed, decoded, pin, decoder, WORK, receipt)

        receipt["stage"] = "proof_comparison"
        receipt["runtime_before_checker"] = runtime_capacity(WORK)
        require_capacity(receipt["runtime_before_checker"], GIB)
        print("Running the full comparison in verified mode", flush=True)
        jobs = min(4, receipt["runtime_before_checker"]["cpu_threads_visible"])
        result = command(receipt["commands"], "proof-comparison",
                         [checker, "--verified", f"--jobs={jobs}", "--compare", "--", "challenge.ndjson", "solution.ndjson"],
                         WORK, 1800, measure=True)
        receipt["proof_checker_exit_status"] = result["exit_status"]
        if result["exit_status"] == 1:
            receipt["status"] = "CHECKER_REJECTED"
            raise ReplayStop("Verified comparison returned semantic rejection (exit 1)")
        receipt["proof_comparison"] = comparison_evidence(
            result, read_output(WORK, result, "stdout"), CHALLENGE_TARGETS, "solution.ndjson",
        )
        receipt["status"] = "COMPARISON_ACCEPTED_AXIOMS_PENDING"

        receipt["stage"] = "axiom_audit"
        print("Measuring the theorem's transitive axiom dependencies", flush=True)
        started = time.monotonic()
        receipt["actual_axiom_closure"] = audit_axioms(WORK / "solution.ndjson", "riemannHypothesis")
        receipt["axiom_audit_elapsed_seconds"] = round(time.monotonic() - started, 3)
        definition = receipt["actual_axiom_closure"]["root_type_definition"]
        if (receipt["actual_axiom_closure"]["root_type_constant"] != "RiemannHypothesis"
                or not definition or definition["name"] != "RiemannHypothesis"):
            receipt["status"] = "COMPARISON_ACCEPTED_ROOT_TYPE_DIFFERS"
            raise ReplayStop("The checked root type is not the named Mathlib proposition")
        if receipt["actual_axiom_closure"]["axioms"] != EXPECTED_AXIOMS:
            receipt["status"] = "COMPARISON_ACCEPTED_AXIOMS_DIFFER"
            raise ReplayStop("Measured axiom closure differs from the published three-axiom result")
        receipt["stage"] = "finished"
        receipt["status"] = "PASS"
    except KeyboardInterrupt:
        receipt["stop_reason"] = "Operator interrupted the run"
    except (subprocess.TimeoutExpired, OSError, ValueError, RuntimeError) as error:
        receipt["stop_reason"] = f"{type(error).__name__}: {error}"
    except Exception as error:
        receipt["stop_reason"] = f"Unexpected {type(error).__name__}: {error}"
        raise
    finally:
        save_receipt(WORK, receipt)
    print(f'REPLAY_STATUS {receipt["status"]}')


run_private_replay()
