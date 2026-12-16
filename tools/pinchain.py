#!/usr/bin/env python3
"""4NDR0MEDA-GDRIVE pin-chain tool — recompute the anchor registry (PIN-CHAIN.md).

Universal Standalone Mode:
  list               print the standalone anchor registry
  verify --local     recompute all registered in-repo anchors.
                     Default anchor: A13-GDRIVE (PROTOCOL.md v1.5 + Drive Addendum).
                     Expected result: OK, 0 FAIL, 0 unreachable.
"""
import argparse
import hashlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent

ANCHORS = [
    (
        "A13-GDRIVE",
        "PROTOCOL.md v1.5 + Drive Addendum",
        "7bdb6834a28afbfdad4605d7d2f5ad1793b5a92765ab1e0d4218d025e7631cf7",
        "PROTOCOL.md",
    ),
]


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def verify_local(results: list) -> None:
    for aid, label, expected, relpath in ANCHORS:
        target = HERE / relpath
        if target.exists():
            actual = sha(target.read_bytes())
            results.append((
                f"{aid} {label}",
                "OK" if actual == expected else "FAIL",
                expected if actual != expected else "",
            ))
        else:
            results.append((f"{aid} {label}", "UNREACHABLE", f"{relpath} absent"))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["list", "verify"])
    ap.add_argument("--local", action="store_true")
    args = ap.parse_args()

    if args.cmd == "list":
        for aid, label, value, relpath in ANCHORS:
            print(f"{aid}  {label:<34} {value}  ({relpath})")
        return 0

    results: list = []
    verify_local(results)

    fails = 0
    for label, status, note in results:
        line = f"{status:<11} {label}"
        if note:
            line += f"  (expected {note[:16]}…)" if status == "FAIL" else f"  ({note})"
        print(line)
        if status == "FAIL":
            fails += 1
    unreach = sum(1 for _, s, _ in results if s == "UNREACHABLE")
    print(f"PINCHAIN VERIFY: {'FAIL' if fails else 'OK'} — {len(results)} anchors checked, {fails} FAIL, "
          f"{unreach} unreachable")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
