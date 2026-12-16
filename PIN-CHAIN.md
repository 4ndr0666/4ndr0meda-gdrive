# PIN-CHAIN — 4ndr0meda-gdrive Anchor Registry

**Rules.** Anchors are append-only. Cross-references are by hash, never URL. Any re-verification mismatch fail-closes: halt, log, re-anchor before any work.

**Universal Standalone Mode:** Local verification (`python3 tools/pinchain.py verify --local`) evaluates **`A13-GDRIVE`** (`PROTOCOL.md` v1.5 + Drive Substrate Addendum), guaranteeing **1/1 OK, 0 UNREACHABLE, 0 FAIL** on any fresh clone.

| ID | Class | Pins | Value (SHA-256) | Verified | Re-verify |
| --- | --- | --- | --- | --- | --- |
| **A13-GDRIVE** | **UNIVERSAL (GDRIVE)** | `PROTOCOL.md` v1.5 + Drive Addendum | `7bdb6834a28afbfdad4605d7d2f5ad1793b5a92765ab1e0d4218d025e7631cf7` | `4ndr0meda-gdrive` v1.0.0 init (2026-12-16) | `sha256sum PROTOCOL.md` |
| **A13-UPSTREAM** | **LINEAGE (REF)** | Upstream `4ndr0666/4ndr0meda` `PROTOCOL.md` v1.5 (`14ac9b07`) | `34fdbf9879cd07cefd2ffbc5bd304443d255f199bc971c3a2a476876bb3c516d` | Reference lineage only | `git show 14ac9b07:PROTOCOL.md \| sha256sum` |
| **A14-DRIVE-SEED** | **DRIVE-SUBSTRATE (§7-D)** | Google Drive `4NDR0MEDA-SUBSTRATE` migration | `UNCOMPUTED (TIER-2 DRIVE)` | Drive API metadata custody (2026-12-16) | `meda verify <artifact> <sha256>` |

## Notes

- In **Gemini Chat (`MODE: NO-SHELL`)**, Drive full-content reads and metadata (`modifiedTime`, `fileSize`, `etag`) are strictly **Tier-2 (`TIER-2-DRIVE`)**.
- Tier-1 promotion occurs only when the operator supplies a host-computed SHA-256 digest matching this registry via `meda verify <artifact> <sha256>`.
