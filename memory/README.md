# `memory/` — Working-State Structure & Frozen Lineage Note

## Active Drive-Native Canonical Docs (In-Place Google Docs, Extensionless)
- `PROJECT_STATE` — Rewritten in full at every `meda c3` session close.
- `decisions-ledger` — Append-only adjudication rulings (`DECISION`, `RATIONALE`, `ALTERNATIVES REJECTED`).
- `open-threads` — Closed status set (`OPEN`, `BLOCKED(on:X)`, `PENDING-RULING`, `PENDING-VERIFY`, `CLOSED(evidence)`, `WITHDRAWN(reason)`).
- `findings` — Verified findings with evidence or explicit confidence labels.

## Frozen Historical Git-Lineage Artifacts (Read-Only)
- `memory/WORKLOG.md` and `memory/capture-chain.jsonl` are **frozen historical Git-lineage artifacts** imported from `4ndr0666/neon_working_memory` (through `seq_no=69`).
- **Do not append new Drive sessions to them.** Active Drive-native continuity lives in root **`worklog`** and **`captures/`** (`C1`/`C2`/`C3` checkpoints).

## Drive Format / Auto-Conversion Notes
- Extensionless native Google Docs are edited in place via `docs_agent` (Gate A duplicate-safe).
- Uploaded `.md`/`.txt` files auto-convert to Google Docs (`.txt` extension is stripped, e.g., `LATEST-ECHO.txt` -> `LATEST-ECHO`).
- `.sh`, `.py`, `.json`, `.jsonl`, `.png`, and `.svg` files stay raw with extensions intact.
