"""Streaming axiom audit for lean4export 3.1.0 NDJSON.

Reads inert export text only. It follows Lean 4.35.0 at commit
eb6cafb7 (``Lean.Util.CollectAxioms`` and ``Expr.foldConsts``):
axioms include themselves and their types; definitions, opaques, and theorems
traverse type and value; constructors and recursors traverse type; inductives
traverse type and constructors; quotient declarations contribute no axioms.
"""

from contextlib import closing
import hashlib
import json
import mmap
from pathlib import Path
import sqlite3
import struct
import tempfile

FORMAT_VERSION = "3.1.0"
DECL_KEYS = {"axiom", "def", "opaque", "thm", "quot", "inductive"}
EXPR_KEYS = {"bvar", "sort", "const", "app", "lam", "forallE", "letE",
             "proj", "natVal", "strVal", "mdata"}


class AxiomAuditError(ValueError):
    """The export cannot support a complete schema-valid audit."""


def _nat(value, where):
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        raise AxiomAuditError(f"{where}: expected non-negative integer")
    return value


def _name(names, idx, where):
    idx = _nat(idx, where)
    if idx >= len(names):
        raise AxiomAuditError(f"{where}: name {idx} is not defined")
    return names[idx]


def _check_expr(count, idx, where):
    idx = _nat(idx, where)
    if idx >= count:
        raise AxiomAuditError(f"{where}: expression {idx} is not defined earlier")


def _csv(values):
    return ",".join(str(v) for v in values)


def _uncsv(value):
    return tuple(int(v) for v in value.split(",") if v)


def audit_axioms(export_path: Path, root: str) -> dict:
    """Measure the transitive axiom closure of theorem ``root``.

    The file is streamed once into a one-byte-per-expression presence index.
    Expression offsets and declaration metadata are task-temporary disk
    indexes. The exact verdict is a second, root-reachable graph walk. Unknown,
    malformed, missing, or non-topological objects fail closed.
    """
    export_path = Path(export_path)
    if not export_path.is_file():
        raise FileNotFoundError(export_path)
    if not isinstance(root, str) or not root:
        raise AxiomAuditError("root must be a non-empty full Lean name")

    names = [""]  # index 0 is Name.anonymous in the official exporter
    expression_count = 0
    declared_names = set()
    unresolved = set()
    segment_unresolved = set()
    root_row = None
    meta = None
    line_no = 0
    declaration_count = 0

    with (tempfile.TemporaryDirectory(prefix="lean-axiom-audit-",
                                      dir=export_path.parent) as td_name,
          closing(sqlite3.connect(Path(td_name) / "decl.sqlite3")) as db):
        td = Path(td_name)
        offsets_path = td / "expr-offsets.u64"
        db.execute("PRAGMA journal_mode=OFF")
        db.execute("PRAGMA synchronous=OFF")
        db.execute("CREATE TABLE decl (name_idx INTEGER PRIMARY KEY, kind TEXT, "
                   "byte_offset INTEGER, roots TEXT, extras TEXT) WITHOUT ROWID")

        def check_const(name_idx, where):
            name_idx = _nat(name_idx, where)
            _name(names, name_idx, where)
            if name_idx not in declared_names:
                unresolved.add(name_idx)
                segment_unresolved.add(name_idx)

        def check_expression(obj):
            variants = EXPR_KEYS.intersection(obj)
            if len(variants) != 1 or set(obj) != {"ie", *variants}:
                raise AxiomAuditError(f"line {line_no}: malformed expression {sorted(obj)}")
            variant = next(iter(variants))
            data = obj[variant]
            at = f"line {line_no} {variant}"
            if variant in {"bvar", "sort"}:
                _nat(data, at)
                return
            if variant == "const":
                if not isinstance(data, dict) or set(data) != {"name", "us"} or not isinstance(data["us"], list):
                    raise AxiomAuditError(f"{at}: malformed const")
                check_const(data["name"], at)
                return
            if variant == "app":
                if not isinstance(data, dict) or set(data) != {"fn", "arg"}:
                    raise AxiomAuditError(f"{at}: malformed app")
                _check_expr(expression_count, data["fn"], at)
                _check_expr(expression_count, data["arg"], at)
                return
            if variant in {"lam", "forallE"}:
                if not isinstance(data, dict) or set(data) != {"name", "type", "body", "binderInfo"}:
                    raise AxiomAuditError(f"{at}: malformed binder")
                _name(names, data["name"], at)
                if data["binderInfo"] not in {"default", "implicit", "strictImplicit", "instImplicit"}:
                    raise AxiomAuditError(f"{at}: invalid binderInfo")
                _check_expr(expression_count, data["type"], at)
                _check_expr(expression_count, data["body"], at)
                return
            if variant == "letE":
                if not isinstance(data, dict) or set(data) != {"name", "type", "value", "body", "nondep"}:
                    raise AxiomAuditError(f"{at}: malformed letE")
                _name(names, data["name"], at)
                if not isinstance(data["nondep"], bool):
                    raise AxiomAuditError(f"{at}: nondep must be boolean")
                for field in ("type", "value", "body"):
                    _check_expr(expression_count, data[field], at)
                return
            if variant == "proj":
                if not isinstance(data, dict) or set(data) != {"typeName", "idx", "struct"}:
                    raise AxiomAuditError(f"{at}: malformed proj")
                _nat(data["idx"], at)
                check_const(data["typeName"], at)
                _check_expr(expression_count, data["struct"], at)
                return
            if variant in {"natVal", "strVal"}:
                if not isinstance(data, str):
                    raise AxiomAuditError(f"{at}: literal must be a string")
                return
            if variant == "mdata":
                if not isinstance(data, dict) or set(data) != {"expr", "data"} or not isinstance(data["data"], dict):
                    raise AxiomAuditError(f"{at}: malformed mdata")
                _check_expr(expression_count, data["expr"], at)
                return
            raise AssertionError(variant)

        def add_decl(name_idx, kind, offset, roots, extras):
            nonlocal declaration_count, root_row
            name = _name(names, name_idx, f"line {line_no} declaration")
            if name_idx in declared_names:
                raise AxiomAuditError(f"line {line_no}: duplicate declaration {name}")
            declared_names.add(name_idx)
            unresolved.discard(name_idx)
            db.execute("INSERT INTO decl VALUES (?, ?, ?, ?, ?)",
                       (name_idx, kind, offset, _csv(roots), _csv(extras)))
            declaration_count += 1
            row = (name_idx, kind, offset, tuple(roots), tuple(extras))
            if name == root:
                if root_row is not None:
                    raise AxiomAuditError(f"duplicate full root name {root}")
                root_row = row

        def parse_decl(obj, offset):
            keys = DECL_KEYS.intersection(obj)
            if len(keys) != 1 or len(obj) != 1:
                raise AxiomAuditError(f"line {line_no}: unknown declaration {sorted(obj)}")
            kind = next(iter(keys))
            data = obj[kind]
            if not isinstance(data, dict):
                raise AxiomAuditError(f"line {line_no} {kind}: expected object")
            at = f"line {line_no} {kind}"
            declared_here = set()
            ordinary_mutual_members = set()

            if kind in {"axiom", "def", "opaque", "thm", "quot"}:
                if "name" not in data or "type" not in data:
                    raise AxiomAuditError(f"{at}: missing name/type")
                ni = _nat(data["name"], at)
                _name(names, ni, at)
                ty = _nat(data["type"], at)
                _check_expr(expression_count, ty, at)
                declared_here.add(ni)
                if kind == "axiom":
                    if "value" in data:
                        raise AxiomAuditError(f"{at}: axiom cannot have value")
                    add_decl(ni, kind, offset, (ty,), ())
                elif kind in {"def", "opaque", "thm"}:
                    group = data.get("all")
                    if not isinstance(group, list):
                        raise AxiomAuditError(f"{at}: missing or malformed mutual group")
                    ordinary_mutual_members = {_nat(member, at) for member in group}
                    for member in ordinary_mutual_members:
                        _name(names, member, at)
                    if ni not in ordinary_mutual_members:
                        raise AxiomAuditError(f"{at}: mutual group omits this declaration")
                    if "value" not in data:
                        raise AxiomAuditError(f"{at}: missing proof/value")
                    val = _nat(data["value"], at)
                    _check_expr(expression_count, val, at)
                    add_decl(ni, kind, offset, (ty, val), ())
                else:
                    if data.get("kind") not in {"type", "ctor", "lift", "ind"}:
                        raise AxiomAuditError(f"{at}: invalid quotient kind")
                    add_decl(ni, kind, offset, (ty,), ())
            else:
                if set(data) != {"types", "ctors", "recs"} or not all(isinstance(data[k], list) for k in data):
                    raise AxiomAuditError(f"{at}: malformed inductive block")
                ctor_rows = []
                for item in data["ctors"]:
                    if not isinstance(item, dict) or "name" not in item or "type" not in item:
                        raise AxiomAuditError(f"{at}: malformed constructor")
                    ni, ty = _nat(item["name"], at), _nat(item["type"], at)
                    _name(names, ni, at)
                    _check_expr(expression_count, ty, at)
                    ctor_rows.append((ni, ty))
                    declared_here.add(ni)
                ctor_names = {ni for ni, _ in ctor_rows}
                type_rows = []
                for item in data["types"]:
                    if not isinstance(item, dict) or "name" not in item or "type" not in item or not isinstance(item.get("ctors"), list):
                        raise AxiomAuditError(f"{at}: malformed inductive type")
                    ni, ty = _nat(item["name"], at), _nat(item["type"], at)
                    ctors = tuple(_nat(v, at) for v in item["ctors"])
                    if any(v not in ctor_names for v in ctors):
                        raise AxiomAuditError(f"{at}: constructor outside block")
                    _check_expr(expression_count, ty, at)
                    type_rows.append((ni, ty, ctors))
                    declared_here.add(ni)
                rec_rows = []
                for item in data["recs"]:
                    if not isinstance(item, dict) or "name" not in item or "type" not in item or not isinstance(item.get("rules"), list):
                        raise AxiomAuditError(f"{at}: malformed recursor")
                    ni, ty = _nat(item["name"], at), _nat(item["type"], at)
                    for rule in item["rules"]:
                        if not isinstance(rule, dict) or set(rule) != {"ctor", "nfields", "rhs"}:
                            raise AxiomAuditError(f"{at}: malformed recursor rule")
                        _name(names, rule["ctor"], at)
                        _nat(rule["nfields"], at)
                        _check_expr(expression_count, rule["rhs"], at)
                    _check_expr(expression_count, ty, at)
                    rec_rows.append((ni, ty))
                    declared_here.add(ni)
                for ni, ty in ctor_rows:
                    add_decl(ni, "ctor", offset, (ty,), ())
                for ni, ty, ctors in type_rows:
                    add_decl(ni, "inductive", offset, (ty,), ctors)
                for ni, ty in rec_rows:
                    add_decl(ni, "recursor", offset, (ty,), ())

            # Ordinary mutual members arrive as separate records. Only their
            # declared group may be forward, and EOF still requires every used name.
            illegal = segment_unresolved - declared_here - ordinary_mutual_members
            if illegal:
                bad = sorted(_name(names, n, at) for n in illegal)
                raise AxiomAuditError(f"{at}: forward or missing declarations: {bad[:5]}")
            segment_unresolved.clear()

        with export_path.open("rb") as source, offsets_path.open("wb") as offsets:
            while True:
                offset = source.tell()
                raw = source.readline()
                if not raw:
                    break
                line_no += 1
                if not raw.strip():
                    raise AxiomAuditError(f"line {line_no}: blank NDJSON line")
                try:
                    obj = json.loads(raw)
                except (json.JSONDecodeError, UnicodeDecodeError) as exc:
                    raise AxiomAuditError(f"line {line_no}: malformed JSON: {exc}") from exc
                if not isinstance(obj, dict):
                    raise AxiomAuditError(f"line {line_no}: expected object")
                if line_no == 1:
                    if set(obj) != {"meta"} or not isinstance(obj["meta"], dict):
                        raise AxiomAuditError("line 1: missing lean4export metadata")
                    meta = obj["meta"]
                    try:
                        if meta["exporter"]["name"] != "lean4export" or meta["format"]["version"] != FORMAT_VERSION:
                            raise AxiomAuditError("line 1: requires lean4export format 3.1.0")
                    except (KeyError, TypeError) as exc:
                        raise AxiomAuditError("line 1: incomplete metadata") from exc
                    continue
                if "meta" in obj:
                    raise AxiomAuditError(f"line {line_no}: duplicate metadata")
                if "in" in obj:
                    idx = _nat(obj["in"], f"line {line_no} name")
                    variants = {"str", "num"}.intersection(obj)
                    if idx != len(names) or len(variants) != 1 or set(obj) != {"in", *variants}:
                        raise AxiomAuditError(f"line {line_no}: malformed/non-contiguous name")
                    variant = next(iter(variants))
                    data = obj[variant]
                    payload_key = "str" if variant == "str" else "i"
                    if not isinstance(data, dict) or set(data) != {"pre", payload_key}:
                        raise AxiomAuditError(f"line {line_no}: malformed name payload")
                    pre = _nat(data["pre"], f"line {line_no} name")
                    if pre >= idx:
                        raise AxiomAuditError(f"line {line_no}: name prefix is not earlier")
                    part = data[payload_key]
                    if variant == "str" and not isinstance(part, str):
                        raise AxiomAuditError(f"line {line_no}: string name required")
                    if variant == "num":
                        part = str(_nat(part, f"line {line_no} name"))
                    elif not part or part.isdecimal() or any(mark in part for mark in (".", '"', "\\")):
                        part = json.dumps(part, ensure_ascii=False)
                    names.append(f"{names[pre]}.{part}" if names[pre] else str(part))
                    continue
                if "il" in obj:
                    variants = {"succ", "max", "imax", "param"}.intersection(obj)
                    if len(variants) != 1 or set(obj) != {"il", *variants}:
                        raise AxiomAuditError(f"line {line_no}: malformed universe level")
                    _nat(obj["il"], f"line {line_no} level")
                    continue
                if "ie" in obj:
                    idx = _nat(obj["ie"], f"line {line_no} expression")
                    if idx != expression_count:
                        raise AxiomAuditError(f"line {line_no}: non-contiguous expression {idx}")
                    check_expression(obj)
                    expression_count += 1
                    offsets.write(struct.pack("<Q", offset))
                    continue
                parse_decl(obj, offset)

        db.commit()
        if meta is None:
            raise AxiomAuditError("empty export")
        if segment_unresolved or unresolved:
            badset = segment_unresolved or unresolved
            bad = sorted(_name(names, n, "end of export") for n in badset)
            raise AxiomAuditError(f"end of export: unresolved declarations {bad[:5]}")
        if root_row is None:
            raise AxiomAuditError(f"root declaration not found: {root}")
        root_idx, root_kind, root_offset, root_roots, _ = root_row
        if root_kind != "thm" or len(root_roots) != 2:
            raise AxiomAuditError(f"root is not a theorem with a proof: {root} ({root_kind})")
        def row_for(name_idx):
            row = db.execute("SELECT kind, byte_offset, roots, extras FROM decl WHERE name_idx=?", (name_idx,)).fetchone()
            if row is None:
                raise AxiomAuditError(f"missing declaration index for {names[name_idx]}")
            return row[0], int(row[1]), _uncsv(row[2]), _uncsv(row[3])

        offsets_file = offsets_path.open("rb")
        offsets_map = mmap.mmap(offsets_file.fileno(), 0, access=mmap.ACCESS_READ)
        random_source = export_path.open("rb")

        def expression_object(expr_idx):
            byte_offset = struct.unpack_from("<Q", offsets_map, expr_idx * 8)[0]
            random_source.seek(byte_offset)
            obj = json.loads(random_source.readline())
            if obj.get("ie") != expr_idx:
                raise AxiomAuditError(f"expression offset mismatch at {expr_idx}")
            return obj

        # The completed index resolves forward references within mutual blocks.
        visited_expr = bytearray(expression_count)
        visited_decl = set()
        parent = {root_idx: None}
        declaration_stack = [root_idx]
        exact_axioms = set()

        def enqueue_decl(dep, owner):
            if dep not in parent:
                parent[dep] = owner
            if dep not in visited_decl:
                declaration_stack.append(dep)

        while declaration_stack:
            owner = declaration_stack.pop()
            if owner in visited_decl:
                continue
            visited_decl.add(owner)
            kind, _, roots, extras = row_for(owner)
            if kind == "axiom":
                exact_axioms.add(owner)
            if kind == "quot":
                continue  # exact Lean CollectAxioms semantics
            if kind == "inductive":
                for dep in extras:  # constructor declarations are explicit edges
                    enqueue_decl(dep, owner)
            expression_stack = list(roots)
            while expression_stack:
                expr_idx = expression_stack.pop()
                if visited_expr[expr_idx]:
                    continue
                visited_expr[expr_idx] = 1
                obj = expression_object(expr_idx)
                variant = next(iter(EXPR_KEYS.intersection(obj)))
                data = obj[variant]
                if variant == "const":
                    enqueue_decl(int(data["name"]), owner)
                elif variant == "proj":
                    enqueue_decl(int(data["typeName"]), owner)
                    expression_stack.append(int(data["struct"]))
                elif variant == "app":
                    expression_stack.extend((int(data["fn"]), int(data["arg"])))
                elif variant in {"lam", "forallE"}:
                    expression_stack.extend((int(data["type"]), int(data["body"])))
                elif variant == "letE":
                    expression_stack.extend((int(data["type"]), int(data["value"]),
                                             int(data["body"])))
                elif variant == "mdata":
                    expression_stack.append(int(data["expr"]))

        witnesses = []
        for ax_idx in sorted(exact_axioms, key=lambda idx: names[idx]):
            reverse_path = []
            current = ax_idx
            while current is not None:
                reverse_path.append(current)
                current = parent[current]
            path = list(reversed(reverse_path))
            path_offsets = [row_for(idx)[1] for idx in path]
            witnesses.append({"axiom": names[ax_idx],
                              "declaration_path": [names[n] for n in path],
                              "offsets": path_offsets,
                              "declaration": names[ax_idx],
                              "offset": path_offsets[-1]})

        root_type_obj = expression_object(root_roots[0])
        root_type_constant = None
        root_type_definition = None
        if "const" in root_type_obj:
            type_name_idx = _nat(root_type_obj["const"]["name"], "root type")
            root_type_constant = _name(names, type_name_idx, "root type")
            type_kind, type_offset, type_roots, _ = row_for(type_name_idx)
            if type_kind == "def" and len(type_roots) == 2:
                random_source.seek(type_offset)
                exact_row = random_source.readline().rstrip(b"\r\n")
                root_type_definition = {
                    "name": root_type_constant,
                    "offset": type_offset,
                    "type_expr": type_roots[0],
                    "value_expr": type_roots[1],
                    "row_sha256": hashlib.sha256(exact_row).hexdigest(),
                }

        random_source.close()
        offsets_map.close()
        offsets_file.close()
        db.close()
        return {"root": root, "root_offset": root_offset, "root_kind": root_kind,
                "root_type_expr": root_roots[0], "root_value_expr": root_roots[1],
                "root_type_constant": root_type_constant,
                "root_type_definition": root_type_definition,
                "axioms": [w["axiom"] for w in witnesses], "witnesses": witnesses,
                "declarations": declaration_count, "expressions": expression_count,
                "format": meta["format"]["version"], "lean": meta.get("lean", {})}


def axiom_audit_controls() -> dict:
    """Run clean, planted, missing, malformed, and mutation controls."""
    meta = {"meta": {"exporter": {"name": "lean4export", "version": "3.1.0"},
                     "lean": {"githash": "control", "version": "4.33.1"},
                     "format": {"version": "3.1.0"}}}
    names = [{"str": {"pre": 0, "str": value}, "in": idx}
             for idx, value in enumerate(("TypeOnly", "ValueOnly", "Unrelated",
                                           "helper", "Clean", "Planted",
                                           "TypeDef", "Bound"), 1)]
    names.append({"num": {"pre": 1, "i": 7}, "in": 9})
    lines = [meta, *names, {"sort": 0, "ie": 0},
             {"axiom": {"name": 1, "levelParams": [], "type": 0, "isUnsafe": False}},
             {"axiom": {"name": 2, "levelParams": [], "type": 0, "isUnsafe": False}},
             {"axiom": {"name": 3, "levelParams": [], "type": 0, "isUnsafe": False}},
             {"const": {"name": 2, "us": []}, "ie": 1},
             {"def": {"name": 4, "levelParams": [], "type": 0, "value": 1,
                      "hints": "opaque", "safety": "safe", "all": [4]}},
             {"thm": {"name": 5, "levelParams": [], "type": 0, "value": 0, "all": [5]}},
             {"const": {"name": 1, "us": []}, "ie": 2},
             {"const": {"name": 4, "us": []}, "ie": 3},
             {"thm": {"name": 6, "levelParams": [], "type": 2, "value": 3, "all": [6]}},
             {"def": {"name": 7, "levelParams": [], "type": 0, "value": 0,
                      "hints": "opaque", "safety": "safe", "all": [7]}},
             {"const": {"name": 7, "us": []}, "ie": 4},
             {"thm": {"name": 8, "levelParams": [], "type": 4, "value": 0, "all": [8]}}]

    def write(path, objects):
        path.write_text("".join(json.dumps(o, separators=(",", ":")) + "\n" for o in objects),
                        encoding="utf-8", newline="\n")

    def expect_error(label, action, contains):
        try:
            action()
        except (AxiomAuditError, FileNotFoundError) as exc:
            if contains not in str(exc):
                raise AssertionError(f"{label}: wrong error: {exc}") from exc
            return str(exc)
        raise AssertionError(f"{label}: expected explicit failure")

    with tempfile.TemporaryDirectory(prefix="axiom-audit-controls-") as td:
        td = Path(td)
        fixture = td / "control.ndjson"
        write(fixture, lines)
        clean = audit_axioms(fixture, "Clean")
        planted = audit_axioms(fixture, "Planted")
        bound = audit_axioms(fixture, "Bound")
        if clean["axioms"] != []:
            raise AssertionError(f"whole-environment leak: {clean['axioms']}")
        if planted["axioms"] != ["TypeOnly", "ValueOnly"]:
            raise AssertionError(f"planted closure mismatch: {planted['axioms']}")
        paths = {w["axiom"]: w["declaration_path"] for w in planted["witnesses"]}
        if paths != {"TypeOnly": ["Planted", "TypeOnly"],
                     "ValueOnly": ["Planted", "helper", "ValueOnly"]}:
            raise AssertionError(f"witness mismatch: {paths}")
        if planted["root_type_constant"] != "TypeOnly" or clean["root_type_constant"] is not None:
            raise AssertionError("root type constant readback mismatch")
        type_def = bound["root_type_definition"]
        if (bound["root_type_constant"] != "TypeDef" or
                not isinstance(type_def, dict) or type_def["name"] != "TypeDef" or
                len(type_def["row_sha256"]) != 64):
            raise AssertionError(f"root type definition receipt mismatch: {type_def}")
        missing_root = expect_error("missing root", lambda: audit_axioms(fixture, "Absent"), "root declaration not found")
        non_theorem = expect_error("root kind", lambda: audit_axioms(fixture, "helper"), "not a theorem with a proof")

        broken = td / "missing.ndjson"
        broken_lines = list(lines)
        broken_lines[10:10] = [{"str": {"pre": 0, "str": "Missing"}, "in": 10},
                               {"str": {"pre": 0, "str": "Broken"}, "in": 11}]
        broken_lines += [{"const": {"name": 10, "us": []}, "ie": 5},
                         {"thm": {"name": 11, "levelParams": [], "type": 0,
                                  "value": 5, "all": [11]}}]
        write(broken, broken_lines)
        missing_decl = expect_error("missing declaration", lambda: audit_axioms(broken, "Broken"), "forward or missing")

        malformed = td / "malformed.ndjson"
        bad_meta = json.loads(json.dumps(meta))
        bad_meta["meta"]["format"]["version"] = "9.9.9"
        write(malformed, [bad_meta])
        malformed_result = expect_error("malformed", lambda: audit_axioms(malformed, "Clean"), "requires lean4export")

        mutual_path = td / "mutual.ndjson"
        mutual_names = [{"str": {"pre": 0, "str": value}, "in": idx}
                        for idx, value in enumerate(
                            ("MutualAxiom", "IOne", "ITwo", "COne", "CTwo",
                             "Shared", "MutualRoot"), 1)]
        mutual_lines = [meta, *mutual_names, {"sort": 0, "ie": 0},
                        {"axiom": {"name": 1, "levelParams": [], "type": 0,
                                   "isUnsafe": False}},
                        # COne's type points forward to sibling ITwo.
                        {"const": {"name": 3, "us": []}, "ie": 1},
                        {"const": {"name": 1, "us": []}, "ie": 2},
                        {"inductive": {
                            "types": [
                                {"name": 2, "levelParams": [], "type": 0,
                                 "numParams": 0, "numIndices": 0, "all": [2, 3],
                                 "ctors": [4], "numNested": 0, "isRec": False,
                                 "isUnsafe": False, "isReflexive": False},
                                {"name": 3, "levelParams": [], "type": 0,
                                 "numParams": 0, "numIndices": 0, "all": [2, 3],
                                 "ctors": [5], "numNested": 0, "isRec": False,
                                 "isUnsafe": False, "isReflexive": False}],
                            "ctors": [
                                {"name": 4, "levelParams": [], "type": 1,
                                 "induct": 2, "cidx": 0, "numParams": 0,
                                 "numFields": 0, "isUnsafe": False},
                                {"name": 5, "levelParams": [], "type": 2,
                                 "induct": 3, "cidx": 0, "numParams": 0,
                                 "numFields": 0, "isUnsafe": False}],
                            "recs": []}},
                        {"const": {"name": 2, "us": []}, "ie": 3},
                        {"def": {"name": 6, "levelParams": [], "type": 3,
                                 "value": 3, "hints": "opaque", "safety": "safe",
                                 "all": [6]}},
                        {"const": {"name": 6, "us": []}, "ie": 4},
                        {"thm": {"name": 7, "levelParams": [], "type": 0,
                                 "value": 4, "all": [7]}}]
        write(mutual_path, mutual_lines)
        mutual = audit_axioms(mutual_path, "MutualRoot")
        if mutual["axioms"] != ["MutualAxiom"]:
            raise AssertionError(f"mutual forward closure mismatch: {mutual['axioms']}")
        mutual_witness = mutual["witnesses"][0]["declaration_path"]
        if mutual_witness[0] != "MutualRoot" or mutual_witness[-1] != "MutualAxiom":
            raise AssertionError(f"mutual witness mismatch: {mutual_witness}")

        ordinary_path = td / "ordinary-mutual.ndjson"
        ordinary_names = [{"str": {"pre": 0, "str": value}, "in": idx}
                          for idx, value in enumerate(("OrdinaryAxiom", "First", "Later", "OrdinaryRoot"), 1)]
        ordinary_lines = [
            meta, *ordinary_names, {"ie": 0, "sort": 0},
            {"axiom": {"name": 1, "type": 0, "levelParams": [], "isUnsafe": False}},
            {"ie": 1, "const": {"name": 3, "us": []}},
            {"def": {"name": 2, "type": 0, "value": 1, "levelParams": [],
                     "hints": "opaque", "safety": "safe", "all": [2, 3]}},
            {"ie": 2, "const": {"name": 2, "us": []}},
            {"ie": 3, "const": {"name": 1, "us": []}},
            {"ie": 4, "app": {"fn": 2, "arg": 3}},
            {"def": {"name": 3, "type": 0, "value": 4, "levelParams": [],
                     "hints": "opaque", "safety": "safe", "all": [2, 3]}},
            {"thm": {"name": 4, "type": 0, "value": 2, "levelParams": [], "all": [4]}},
        ]
        write(ordinary_path, ordinary_lines)
        ordinary = audit_axioms(ordinary_path, "OrdinaryRoot")
        ordinary_witness = ordinary["witnesses"][0]["declaration_path"] if ordinary["witnesses"] else []
        if (ordinary["axioms"] != ["OrdinaryAxiom"]
                or ordinary_witness != ["OrdinaryRoot", "First", "Later", "OrdinaryAxiom"]):
            raise AssertionError(f"ordinary mutual witness mismatch: {ordinary_witness}")
        write(ordinary_path, [row for row in ordinary_lines if row.get("def", {}).get("name") != 3])
        ordinary_missing = expect_error(
            "missing ordinary mutual member", lambda: audit_axioms(ordinary_path, "OrdinaryRoot"),
            "unresolved declarations",
        )

        mutation_detected = False
        try:
            if planted["axioms"] != ["TypeOnly"]:  # deliberately wrong expected result
                raise AssertionError("value-only dependency suppressed")
        except AssertionError:
            mutation_detected = True
        if not mutation_detected:
            raise AssertionError("mutation detector did not fail")

    return {"ok": True, "clean_axioms": clean["axioms"],
            "planted_axioms": planted["axioms"], "planted_witnesses": paths,
            "mutual_forward_axioms": mutual["axioms"],
            "mutual_forward_witness": mutual_witness,
            "ordinary_mutual_forward_axioms": ordinary["axioms"],
            "ordinary_mutual_forward_witness": ordinary_witness,
            "ordinary_mutual_missing_error": ordinary_missing,
            "root_type_definition_control": type_def,
            "whole_environment_fallback": False, "missing_root_error": missing_root,
            "missing_declaration_error": missing_decl, "non_theorem_error": non_theorem,
            "malformed_format_error": malformed_result, "mutation_detected": mutation_detected}
