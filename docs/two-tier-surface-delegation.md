# Two-Tier Surface Delegation (`v1.2.0`)

Because shell execution is unavailable across standard Gemini Chat, web, and mobile surfaces—with the **sole exception of Gemini Agentic Platform ("Tasks" / Sandbox VM)**—`4ndr0meda-gdrive` splits execution across two explicit runtime tiers while keeping `4NDR0MEDA-SUBSTRATE` on Google Drive as the single canonical working-memory substrate:

| Dimension | Standard Gemini Chat (`MODE: NO-SHELL`) | Agentic Platform "Tasks" (`MODE: AGENTIC-SANDBOX`) | Host Workstation (`theworkpc`) |
| :--- | :--- | :--- | :--- |
| **Execution** | Google Drive API reads + metadata only | `drive:download_file_content` (`text/plain`) + `tools/reconcile_gdrive_substrate.py` | Native `git` + `sha256sum` + `tools/*.py` |
| **Gates** | Gate A (listings), Gate B/C (read), Gate D (metadata), §11 liveness | Automated Gate A–D, monotonic `captures/capture-chain`, `LATEST-ECHO` 7d liveness + `HEAD` lockstep | Full Class A–D + Git ancestry |
| **Custody Tier** | `TIER-2-DRIVE` | `TIER-2-EXPORT-HASH` (never claimed as `TIER-1-OPERATOR`) | `TIER-1-OPERATOR` (via `meda verify`) |

## Canonical Parity Additions (`v1.2.0`)
1. `captures/capture-chain`: single append-only Drive capture ledger mirroring `memory/capture-chain.jsonl`.
2. `memory/LATEST-ECHO`: required in AFT-1 cold-start probe and `C2`/`C3` lockstep (`sync_check` 7-day ceiling).
3. `text-transition-class`: enforced on all live Drive rows and `root/MANIFEST` (`restore-class` / `continuation-class` remain `TARGET`).
4. Gate D Drive metadata: `modifiedTime`, `fileSize`, and `etag` recorded per canonical doc in `root/MANIFEST`.
5. `sessions/delta-NNN` fallback: if platform policy blocks creating a standalone delta doc, fold the delta into `sessions/session-NNN` under `## Delta` and note the fallback.
