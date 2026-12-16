# MANIFEST — 4ndr0meda-gdrive Custody Ledger

- **Substrate:** `GOOGLE_DRIVE :: 4NDR0MEDA-SUBSTRATE` (mirrored by `4ndr0meda-gdrive` Git repo)
- **seq_no:** `0` (template baseline; increment monotonically on every `C2`/`C3` capture)
- **prev_capture_ref:** `GENESIS`
- **capture_point:** `C2`
- **restorability_class:** `restore-class`
- **verification_tier:** `TIER-2-DRIVE` (`MODE: NO-SHELL` §7-D)

## Tree Manifest vs. Drive Custody Ledger
- `MANIFEST.sha256` pins the immutable protocol, docs, prompts, runbooks, templates, tools, and assets tree (verified via `python3 tools/manifest.py verify`).
- `MANIFEST.md` (and root `MANIFEST` Google Doc in Drive) tracks mutable working-state custody (`memory/`, `sessions/`, `captures/`) across Drive `modifiedTime`, `fileSize`, `etag`, and optional operator-supplied SHA-256 digests.

## Canonical Drive Docs (Zero-Duplicate In-Place Edits)
| Canonical Path | Drive Format | Verification Tier | SHA-256 |
| --- | --- | --- | --- |
| `PROTOCOL` | Google Doc | `TIER-2-DRIVE` | See `PIN-CHAIN.md` (`A13-GDRIVE`) |
| `GENESIS` | Google Doc | `TIER-2-DRIVE` | `UNCOMPUTED (TIER-2 DRIVE)` |
| `PIN-CHAIN` | Google Doc | `TIER-2-DRIVE` | `UNCOMPUTED (TIER-2 DRIVE)` |
| `WITNESS-CORE` | Google Doc | `TIER-2-DRIVE` | `UNCOMPUTED (TIER-2 DRIVE)` |
| `MANIFEST` | Google Doc | `TIER-2-DRIVE` | Self-stamping excluded |
| `worklog` | Google Doc | `TIER-2-DRIVE` | `UNCOMPUTED (TIER-2 DRIVE)` |
| `INSTRUMENTS` | Google Doc | `TIER-2-DRIVE` | `UNCOMPUTED (TIER-2 DRIVE)` |
| `memory/PROJECT_STATE` | Google Doc | `TIER-2-DRIVE` | `UNCOMPUTED (TIER-2 DRIVE)` |
| `memory/decisions-ledger` | Google Doc | `TIER-2-DRIVE` | `UNCOMPUTED (TIER-2 DRIVE)` |
| `memory/open-threads` | Google Doc | `TIER-2-DRIVE` | `UNCOMPUTED (TIER-2 DRIVE)` |
| `memory/findings` | Google Doc | `TIER-2-DRIVE` | `UNCOMPUTED (TIER-2 DRIVE)` |
| `sessions/MANIFEST` | Google Doc | `TIER-2-DRIVE` | `UNCOMPUTED (TIER-2 DRIVE)` |
| `captures/C2-000-GENESIS` | Google Doc | `TIER-2-DRIVE` | `UNCOMPUTED (TIER-2 DRIVE)` |
