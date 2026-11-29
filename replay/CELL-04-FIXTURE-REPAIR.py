"""Paste after Cell 02B in the same private Colab session as the failed Cell 3."""

FIXTURE_REPAIR_FILE = "CELL-04-FIXTURE-REPAIR.py"
REPAIRED_AXIOM_CELL = "CELL-02B-AXIOM-AUDIT-REPAIR.py"
REPAIRED_AXIOM_CELL_SHA256 = "d87681656142cd9061de4b99d89474fff6edbad952207c23a60df091df41baa6"
ORIGINAL_AXIOM_CELL = "CELL-02-AXIOM-AUDIT.py"
ORIGINAL_CELL_SHA256 = {
    "CELL-01-REPLAY-SETUP.py": "b34c25188760f979c7102ca5dc8344120783167c484a7329af7f2b4fdab54d3f",
    "CELL-02-AXIOM-AUDIT.py": "e3e891fdece8b9c060cad8765fc04bb9904f1f0d82a86896e5c3eb8771b59384",
    "CELL-03-RUN-AND-SAVE.py": "415c64d633d3efdfa6b33fcdf503d210dea3506bcd8e0222c05a027d67f4f11f",
}
REPAIRED_FIXTURE_URL = (
    "https://raw.githubusercontent.com/leanprover/con-ron/"
    "3f22699b8fd370f97fa9a784f7df7c5decf8e100/crates/con-ron/tests/fixtures/ind_mutual_sort_defeq.ndjson"
)
REPAIRED_FIXTURE_PINS = {
    "mc.solution.ndjson": (7675, "4b72cb6e3c590d8bacd1e0ade5c0204643d1da82d63fa3617f3ba458181c5548"),
    "mc.challenge.good.ndjson": (7672, "13e78e37f5706d6a242071396012cac61f7e2089e45d0507a39fb28ac034636d"),
    "mc.challenge.bad.ndjson": (7671, "aefe0d708f3d0ad6c0fa194bedf2b37e03da34d54105d3d317cbbc5870d3700d"),
}
REPAIRED_FIXTURE_FINAL_ROW = b'{"thm":{"all":[28],"levelParams":[2,3],"name":28,"type":90,"value":94}}'


def repaired_challenges(solution_bytes):
    old = REPAIRED_FIXTURE_FINAL_ROW + b"\n"
    if not solution_bytes.endswith(old) or solution_bytes.count(old) != 1:
        raise ReplayStop("The fixture's final theorem record differs")
    meta = json.loads(solution_bytes.split(b"\n", 1)[0])["meta"]
    if meta["format"]["version"] != "3.1.0":
        raise ReplayStop("The fixture is outside NDJSON format 3.1.0")
    outputs = {}
    for filename, type_index in (("mc.challenge.good.ndjson", 90), ("mc.challenge.bad.ndjson", 0)):
        axiom = {"isUnsafe": False, "levelParams": [2, 3], "name": 28, "type": type_index}
        row = json.dumps({"axiom": axiom}, sort_keys=True, separators=(",", ":")).encode("ascii")
        payload = solution_bytes[:-len(old)] + row + b"\n"
        size, digest = REPAIRED_FIXTURE_PINS[filename]
        enforce_identity({"bytes": len(payload), "sha256": hashlib.sha256(payload).hexdigest()},
                         filename, digest, size)
        outputs[filename] = payload
    return outputs


def run_repaired_fixture_pair(work, receipt, checker):
    solution = work / "mc.solution.ndjson"
    size, digest = REPAIRED_FIXTURE_PINS[solution.name]
    receipt["checker_fixture"] = {
        "source": REPAIRED_FIXTURE_URL,
        "source_git_blob": "0e72c8a9e93cd7cc11aef243bc3e6f62cccf644e",
        "format": "3.1.0",
        "files": {solution.name: download(REPAIRED_FIXTURE_URL, solution, digest, size, size)},
    }
    for filename, payload in repaired_challenges(solution.read_bytes()).items():
        path = work / filename
        with path.open("xb") as raw:
            raw.write(payload)
        receipt["checker_fixture"]["files"][filename] = file_identity(path)
    args = [checker, "--verified", "--jobs=1", "--compare", "--"]
    positive = command(receipt["commands"], "control-valid",
                       [*args, "mc.challenge.good.ndjson", solution.name], work, 90)
    observed = comparison_evidence(positive, read_output(work, positive, "stdout"), {"MC.self"},
                                   solution.name, kind="axiom")
    if observed["challenge_declarations"] != 3 or observed["solution_declarations"] != 3:
        raise ReplayStop("Unexpected number of declaration records in the positive fixture")
    receipt["checker_fixture"]["valid_result"] = observed
    negative = command(receipt["commands"], "control-invalid",
                       [*args, "mc.challenge.bad.ndjson", solution.name], work, 90)
    diagnostic = (read_output(work, negative, "stdout") + "\n"
                  + read_output(work, negative, "stderr")).lower()
    if negative["exit_status"] != 1 or not all(fragment in diagnostic for fragment in (
        "rejected", "axiom mc.self is not justified by the solution", "mc.self has another type",
    )):
        raise ReplayStop("The modified statement did not produce the required semantic mismatch (exit 1)")
    receipt["checker_fixture"]["semantic_rejection"] = True


def verify_failed_fixture_run(work, receipt_sha256):
    if not re.fullmatch(r"[a-f0-9]{64}", receipt_sha256):
        raise ReplayStop("Enter the exact SHA-256 printed by the failed Cell 3")
    old_path = work / "replay-receipt.json"
    raw = old_path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != receipt_sha256:
        raise ReplayStop("Prior receipt bytes do not match the saved output")
    previous = json.loads(raw)
    if (previous.get("status") != "NO_VERDICT" or previous.get("stage") != "checker_build_and_controls"
            or previous.get("measured_inputs") != {} or previous.get("proof_comparison") is not None
            or previous.get("actual_axiom_closure") is not None or previous.get("input_pins") != EXPORTS):
        raise ReplayStop("Prior receipt is not the pinned attempt stopped before exports")
    if any((work / f"{name}{suffix}").exists() for name in EXPORTS
           for suffix in (".ndjson", ".ndjson.zst", ".ndjson.partial", ".ndjson.zst.partial")):
        raise ReplayStop("A full export or partial export already exists in the prior attempt")
    old_commands = previous["commands"]
    if any(item["label"] in {"proof-comparison", "control-invalid"} for item in old_commands):
        raise ReplayStop("The previous attempt continued past the parser error")
    failed = [item for item in old_commands if item["label"] == "control-valid"]
    if len(failed) != 1 or failed[0]["exit_status"] != 3:
        raise ReplayStop("Could not identify the exact prior control exit")
    expected_diagnostic = "con-ron: fixture-challenge.ndjson:51: unknown key (byte 14)"
    old_stderr = work / "logs" / "control-valid.stderr.txt"
    if (file_identity(old_stderr) != failed[0]["stderr"]
            or expected_diagnostic not in old_stderr.read_text(encoding="utf-8")):
        raise ReplayStop("Prior stderr differs from the documented parser failure")
    old_challenge = work / "fixture-challenge.ndjson"
    if file_identity(old_challenge) != previous["checker_fixture"][old_challenge.name]:
        raise ReplayStop("Prior challenge bytes differ from the recorded fixture")
    old_rows = old_challenge.read_bytes().splitlines()
    if (json.loads(old_rows[0])["meta"]["format"]["version"] != "3.0.0"
            or "constructorVals" not in json.loads(old_rows[50])["inductive"]):
        raise ReplayStop("The rejected row does not show the expected older export format")

    original_build = previous["checker"]
    checker = work / "target" / "release" / "con-ron"
    if (original_build["source_commit"] != CON_RON_COMMIT
            or original_build["cargo_lock"]["sha256"] != CON_RON_LOCK_SHA256
            or file_identity(work / "con-ron" / "Cargo.lock") != original_build["cargo_lock"]
            or file_identity(checker) != original_build["binary"]):
        raise ReplayStop("The existing checker or its recorded source identity differs")
    return previous, checker, expected_diagnostic


def run_compatible_fixture_repair():
    global WORK, build_checker, run_checker_controls, axiom_audit_controls

    if platform.system() != "Linux" or importlib.util.find_spec("google.colab") is None:
        raise ReplayStop("Use the same already-running Linux Colab kernel")
    original_work = WORK
    if original_work != Path("/content/riemann-compact-replay"):
        raise ReplayStop("Unexpected scratch directory for the previous attempt")
    fresh = original_work / "fixture-repair-01"
    if not original_work.is_dir() or fresh.exists():
        raise ReplayStop("Prior runtime state is missing or this one repair was already attempted")
    prior_digest = input("Paste the failed Cell 3 REPLAY_RESULT_SHA256 value: ").strip().lower()
    previous, checker, diagnostic = verify_failed_fixture_run(original_work, prior_digest)
    current_cells = pasted_cell_identities()
    prior_cells = previous["runner"]["executed_cell_sha256_lf"]
    expected_current = {**ORIGINAL_CELL_SHA256, ORIGINAL_AXIOM_CELL: REPAIRED_AXIOM_CELL_SHA256}
    if any(ORIGINAL_CELL_SHA256.get(name) != digest for name, digest in prior_cells.items()):
        raise ReplayStop("The failed run used source outside the original manifest")
    if any(expected_current.get(name) != digest for name, digest in current_cells.items()):
        raise ReplayStop("Loaded cell source differs from the continuation manifest; load Cell 02B first")
    if current_cells != expected_current or prior_cells != ORIGINAL_CELL_SHA256:
        confirmed = input("After checking the saved Cells 1–3 and Cell 02B against their SHA-256 hashes, type VERIFIED SOURCES: ")
        if confirmed.strip() != "VERIFIED SOURCES":
            raise ReplayStop("Original cell identity could not be confirmed")

    repair_sha = None
    try:
        history = get_ipython().history_manager.input_hist_raw
        repair_source = next(source for source in reversed(history)
                             if re.search(r"^def run_compatible_fixture_repair\(", source, re.MULTILINE))
        normalized = repair_source.replace("\r\n", "\n").rstrip("\n") + "\n"
        repair_sha = hashlib.sha256(normalized.encode("utf-8")).hexdigest()
    except (NameError, AttributeError, StopIteration):
        pass

    original_build, original_controls = build_checker, run_checker_controls
    repaired_axiom_controls = axiom_audit_controls

    def require_ordinary_mutual_control():
        controls = repaired_axiom_controls()
        expected = ["OrdinaryRoot", "First", "Later", "OrdinaryAxiom"]
        if (controls.get("ordinary_mutual_forward_witness") != expected
                or "unresolved declarations" not in controls.get("ordinary_mutual_missing_error", "")):
            raise ReplayStop("The corrected ordinary mutual and missing-member controls did not pass")
        return controls

    def reuse_checker(work, receipt):
        if work != fresh or file_identity(checker) != previous["checker"]["binary"]:
            raise ReplayStop("Checker reuse failed identity verification")
        receipt["checker"] = {**previous["checker"], "reused_from_prior_receipt": True}
        receipt["fixture_repair"] = {
            "prior_receipt_sha256": prior_digest,
            "prior_diagnostic": diagnostic,
            "prior_stderr": file_identity(original_work / "logs" / "control-valid.stderr.txt"),
            "original_cell_manifest": ORIGINAL_CELL_SHA256,
            "replacement_axiom_cell_sha256": REPAIRED_AXIOM_CELL_SHA256,
        }
        executed = receipt["runner"]["executed_cell_sha256_lf"]
        executed[REPAIRED_AXIOM_CELL] = executed.pop(ORIGINAL_AXIOM_CELL, None)
        executed[FIXTURE_REPAIR_FILE] = repair_sha
        print("Reusing the existing SHA-256-verified con-ron binary", flush=True)
        return checker

    try:
        WORK = fresh
        build_checker = reuse_checker
        run_checker_controls = run_repaired_fixture_pair
        axiom_audit_controls = require_ordinary_mutual_control
        run_private_replay()
    finally:
        WORK, build_checker, run_checker_controls = original_work, original_build, original_controls
        axiom_audit_controls = repaired_axiom_controls


run_compatible_fixture_repair()
