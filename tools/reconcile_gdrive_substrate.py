#!/usr/bin/env python3
"""4NDR0MEDA-SUBSTRATE Agentic-Platform ('Tasks') Gate A-D Verifier.

Lifecycle execution layer for MODE: AGENTIC-SANDBOX under 4ndr0meda-gdrive v1.2.0
(Two-Tier Surface Delegation). Runs inside Gemini Agentic Platform 'Tasks' VM
(or locally on exported Drive text/plain snapshots) to preserve 1:1 parity with
Git-native 4NDR0MEDA verification scripts:
  - Gate A: Canonical layout & duplicate-title check (from Drive inventory JSON)
  - Gate B: Monotonic capture-chain verification (captures/capture-chain)
  - Gate C: Restorability-class typing (text-transition-class) & closed-set open-threads
  - Gate D: TIER-2-EXPORT-HASH SHA-256 digesting over Drive text/plain exports
  - Sync  : memory/LATEST-ECHO 7-day liveness + active project HEAD SHA lockstep

Parses both Markdown pipe tables and Google Docs text/plain multi-line exported tables.
Zero external dependencies (Python 3 stdlib only). Never claims TIER-1-OPERATOR for VM export hashes.
"""
import argparse
import datetime as dt
import hashlib
import json
import re
import sys
from pathlib import Path

VALID_POINTS = {"C1", "C2", "C3"}
ALLOWED_DRIVE_CLASS = "text-transition-class"
FORBIDDEN_LIVE_CLASSES = {"restore-class", "continuation-class"}
ECHO_TS_RE = re.compile(r"===\s*STATE ECHO\s*::\s*(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z)\s*::")
CHAIN_ROW_RE = re.compile(
    r"^\|\s*(\d+)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*(C[123])\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|"
)
THREAD_ID_RE = re.compile(r"^T-(?:\d+[a-z]?|C\d+|ARC)$")
ISO_UTC_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")
CLOSED_STATUS_RE = re.compile(
    r"^(OPEN|PENDING-RULING|PENDING-VERIFY|BLOCKED\(on:[^)]+\)|CLOSED\([^)]+\)|WITHDRAWN\([^)]+\))$"
)

CANONICAL_EXPECTED = {
    "root": ["PROTOCOL", "GENESIS", "PIN-CHAIN", "WITNESS-CORE", "MANIFEST", "worklog", "INSTRUMENTS"],
    "memory": ["PROJECT_STATE", "LATEST-ECHO", "decisions-ledger", "open-threads", "findings"],
    "sessions": ["MANIFEST"],
    "captures": ["capture-chain", "C2-000-GENESIS"],
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def check_gate_a(inventory: dict) -> tuple[bool, dict]:
    errors, duplicates = [], []
    resolved = 0
    expected = sum(len(v) for v in CANONICAL_EXPECTED.values())
    for folder, req_titles in CANONICAL_EXPECTED.items():
        items = inventory.get(folder, [])
        seen: dict[str, int] = {}
        for item in items:
            t = item.get("title", "")
            seen[t] = seen.get(t, 0) + 1
        for t, count in seen.items():
            if count > 1:
                duplicates.append(f"{folder}/{t} (count={count})")
                errors.append(f"GATE_A_DUPLICATE: {folder}/{t} appears {count} times")
        for req in req_titles:
            if req in seen:
                resolved += 1
            else:
                errors.append(f"GATE_A_MISSING: {folder}/{req}")
    return len(errors) == 0, {
        "status": "OK" if not errors else "FAIL",
        "resolved": resolved,
        "expected": expected,
        "duplicates": duplicates,
        "errors": errors,
    }


def _parse_capture_chain_rows(text: str) -> list[dict]:
    rows = []
    lines = [ln.lstrip("\ufeff") for ln in text.splitlines()]
    for line in lines:
        m = CHAIN_ROW_RE.match(line.strip())
        if m:
            rows.append(
                {
                    "seq_no": int(m.group(1)),
                    "prev_capture_ref": m.group(2).strip(),
                    "ts_utc": m.group(3).strip(),
                    "capture_point": m.group(4).strip(),
                    "restorability_class": m.group(5).strip(),
                    "note": m.group(6).strip(),
                }
            )
    if rows:
        return rows
    cells = [ln.strip() for ln in lines if ln.strip()]
    i = 0
    while i + 5 < len(cells):
        c0, c1, c2, c3, c4, c5 = cells[i : i + 6]
        if c0.isdigit() and ISO_UTC_RE.match(c2) and c3 in VALID_POINTS:
            rows.append(
                {
                    "seq_no": int(c0),
                    "prev_capture_ref": c1,
                    "ts_utc": c2,
                    "capture_point": c3,
                    "restorability_class": c4,
                    "note": c5,
                }
            )
            i += 6
        else:
            i += 1
    return rows


def check_gate_b_capture_chain(chain_path: Path) -> tuple[bool, dict]:
    errors = []
    if not chain_path.is_file():
        return False, {"status": "FAIL", "rows": 0, "errors": [f"MISSING: {chain_path}"]}
    rows = _parse_capture_chain_rows(chain_path.read_text(encoding="utf-8", errors="replace"))
    if not rows:
        errors.append("GATE_B_EMPTY: no parseable capture-chain rows found")
    else:
        for idx, row in enumerate(rows):
            if idx > 0 and row["seq_no"] != rows[idx - 1]["seq_no"] + 1:
                errors.append(f"GATE_B_GAP: seq_no jumped from {rows[idx - 1]['seq_no']} to {row['seq_no']}")
            if row["capture_point"] not in VALID_POINTS:
                errors.append(f"GATE_C_POINT: seq_no={row['seq_no']} invalid point {row['capture_point']!r}")
            if row["restorability_class"] != ALLOWED_DRIVE_CLASS:
                errors.append(
                    f"GATE_C_CLASS: seq_no={row['seq_no']} uses {row['restorability_class']!r} (must be {ALLOWED_DRIVE_CLASS!r})"
                )
    return len(errors) == 0, {
        "status": "OK" if not errors else "FAIL",
        "rows": len(rows),
        "first_seq": rows[0]["seq_no"] if rows else None,
        "last_seq": rows[-1]["seq_no"] if rows else None,
        "last_point": rows[-1]["capture_point"] if rows else None,
        "errors": errors,
    }


def _parse_open_threads(text: str) -> list[tuple[str, str]]:
    threads: list[tuple[str, str]] = []
    lines = [ln.lstrip("\ufeff") for ln in text.splitlines()]
    for line in lines:
        s = line.strip()
        if s.startswith("| **T-") or s.startswith("| T-"):
            parts = [p.strip().strip("*") for p in s.strip("|").split("|")]
            if len(parts) >= 2 and THREAD_ID_RE.match(parts[0]):
                threads.append((parts[0], parts[1]))
    if threads:
        return threads
    cells = [ln.strip() for ln in lines if ln.strip()]
    i = 0
    while i + 2 < len(cells):
        if THREAD_ID_RE.match(cells[i]):
            threads.append((cells[i], cells[i + 1]))
            i += 3
        else:
            i += 1
    return threads


def check_gate_c_manifest_and_threads(manifest_path: Path, threads_path: Path) -> tuple[bool, dict]:
    errors = []
    manifest_class_verified = False
    if manifest_path.is_file():
        mlines = [ln.lstrip("\ufeff").strip() for ln in manifest_path.read_text(encoding="utf-8", errors="replace").splitlines() if ln.strip()]
        for idx, line in enumerate(mlines):
            low = line.lower()
            if "restorability_class" in low:
                val = line
                if idx + 1 < len(mlines) and ALLOWED_DRIVE_CLASS not in low:
                    val = mlines[idx + 1]
                vlow = val.lower()
                if ALLOWED_DRIVE_CLASS in vlow:
                    manifest_class_verified = True
                for bad in FORBIDDEN_LIVE_CLASSES:
                    if vlow.startswith(bad) or (f"| {bad}" in vlow and "target" not in vlow):
                        errors.append(f"GATE_C_OVERCLAIM: MANIFEST restorability_class asserts {bad!r} on Drive")
        if not manifest_class_verified:
            errors.append("GATE_C_MISSING_CLASS: MANIFEST does not declare text-transition-class")
    else:
        errors.append(f"MISSING: {manifest_path}")

    threads_checked = 0
    if threads_path.is_file():
        parsed = _parse_open_threads(threads_path.read_text(encoding="utf-8", errors="replace"))
        threads_checked = len(parsed)
        if not parsed:
            errors.append("GATE_C_NO_THREADS: no thread rows parsed from open-threads")
        for tid, status in parsed:
            if not CLOSED_STATUS_RE.match(status):
                errors.append(f"GATE_C_STATUS: {tid} has non-closed-set status {status!r}")
    else:
        errors.append(f"MISSING: {threads_path}")

    return len(errors) == 0, {
        "status": "OK" if not errors else "FAIL",
        "manifest_class_verified": manifest_class_verified,
        "threads_checked": threads_checked,
        "errors": errors,
    }


def check_sync_echo(echo_path: Path, state_path: Path, expected_heads: list[str], max_echo_days: int) -> tuple[bool, dict]:
    errors, age_days = [], None
    if not echo_path.is_file():
        errors.append(f"MISSING: {echo_path}")
        echo_txt = ""
    else:
        echo_txt = echo_path.read_text(encoding="utf-8", errors="replace")
        m = ECHO_TS_RE.search(echo_txt)
        if not m:
            errors.append("SYNC_ECHO_FORMAT: missing ISO-8601 UTC STATE ECHO header")
        else:
            echo_dt = dt.datetime.strptime(m.group(1), "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc)
            age_days = round((dt.datetime.now(dt.timezone.utc) - echo_dt).total_seconds() / 86400.0, 2)
            if age_days > max_echo_days:
                errors.append(f"SYNC_STALE_ECHO: age={age_days}d exceeds {max_echo_days}d limit")
    state_txt = state_path.read_text(encoding="utf-8", errors="replace") if state_path.is_file() else ""
    combined = echo_txt + "\n" + state_txt
    missing_heads = []
    for spec in expected_heads:
        name, sha = spec.split("=", 1) if "=" in spec else (spec, spec)
        if sha[:7] not in combined:
            missing_heads.append(f"{name}@{sha[:7]}")
            errors.append(f"SYNC_DRIFT: {name} HEAD {sha[:7]} not found in LATEST-ECHO or PROJECT_STATE")
    return len(errors) == 0, {
        "status": "OK" if not errors else "FAIL",
        "echo_age_days": age_days,
        "missing_heads": missing_heads,
        "errors": errors,
    }


def compute_export_hashes(export_dir: Path) -> dict[str, dict]:
    digests = {}
    if not export_dir.is_dir():
        return digests
    for p in sorted(export_dir.rglob("*")):
        if p.is_file():
            digests[str(p.relative_to(export_dir))] = {
                "tier": "TIER-2-EXPORT-HASH",
                "sha256": sha256_file(p),
                "bytes": p.stat().st_size,
            }
    return digests


def main() -> int:
    ap = argparse.ArgumentParser(description="4NDR0MEDA-SUBSTRATE Agentic-Task Gate A-D verifier.")
    ap.add_argument("--export-dir", required=True, help="Directory of exported canonical Drive docs (text/plain)")
    ap.add_argument("--inventory-json", default=None, help="Optional Drive folder inventory JSON for Gate A/D")
    ap.add_argument("--expect-head", action="append", default=[], help="Expected project HEAD as <name>=<sha>")
    ap.add_argument("--max-echo-days", type=int, default=7, help="Max LATEST-ECHO age in days (default: 7)")
    ap.add_argument("--json", action="store_true", help="Emit JSON receipt")
    args = ap.parse_args()

    exp = Path(args.export_dir).resolve()
    report: dict = {
        "receipt_version": "4NDR0MEDA-GDRIVE-TASK-RECEIPT-1.2",
        "ts_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "mode": "AGENTIC-SANDBOX (DELEGATED TASKS)",
        "verification_tier": "TIER-2-EXPORT-HASH",
        "gates": {},
    }
    all_ok = True
    if args.inventory_json:
        ok_a, res_a = check_gate_a(json.loads(Path(args.inventory_json).read_text(encoding="utf-8")))
        report["gates"]["GATE_A"] = res_a
        all_ok = all_ok and ok_a
    ok_b, res_b = check_gate_b_capture_chain(exp / "captures" / "capture-chain.txt")
    report["gates"]["GATE_B"] = res_b
    all_ok = all_ok and ok_b
    ok_c, res_c = check_gate_c_manifest_and_threads(exp / "root" / "MANIFEST.txt", exp / "memory" / "open-threads.txt")
    report["gates"]["GATE_C"] = res_c
    all_ok = all_ok and ok_c
    ok_s, res_s = check_sync_echo(exp / "memory" / "LATEST-ECHO.txt", exp / "memory" / "PROJECT_STATE.txt", args.expect_head, args.max_echo_days)
    report["gates"]["SYNC_LOCKSTEP"] = res_s
    all_ok = all_ok and ok_s
    report["export_hashes"] = compute_export_hashes(exp)
    report["status"] = "VERIFIED" if all_ok else "HALT"

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"=== 4NDR0MEDA-GDRIVE TASK RECEIPT :: {report['status']} ({report['ts_utc']}) ===")
        print(f"MODE : {report['mode']} | TIER : {report['verification_tier']}")
        for gname, gres in report["gates"].items():
            print(f"  [{gres['status']}] {gname}")
            for err in gres.get("errors", []):
                print(f"      - {err}")
        print(f"  [INFO] Exported files hashed (TIER-2-EXPORT-HASH): {len(report['export_hashes'])}")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
