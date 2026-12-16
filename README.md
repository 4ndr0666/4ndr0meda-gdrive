### 4NDR0MEDA-Gdrive
<p align="center">
<img src="assets/4ndr0meda-hero-banner.png" alt="4NDR0MEDA-Gdrive — Ψ glyph, dashed orbit rings, hexagonal containment" width="720">
</p>

Google Drive substrate variant of [`4ndr0666/4ndr0meda`](https://github.com/4ndr0666/4ndr0meda) — running standalone **4NDR0MEDA** sessions natively in Gemini Chat using a dedicated Google Drive folder (**`4NDR0MEDA-SUBSTRATE`**) as the single canonical substrate of record.

## Key Differences from Upstream `4ndr0meda` (Git Variant)
- **Single-substrate Drive root (`§12`):** `4NDR0MEDA-SUBSTRATE` replaces sibling Git working-memory repos.
- **Honest Tier-2 custody (`§7-D`):** Declares `MODE: NO-SHELL — verification debt: N anchors` when Gemini Chat lacks a host SHA-256 runtime; promotes to Tier-1 only via operator-supplied digests (`meda verify <artifact> <sha256>`).
- **Extensionless native Google Docs:** Active canonical docs (`PROTOCOL`, `GENESIS`, `PIN-CHAIN`, `WITNESS-CORE`, `MANIFEST`, `worklog`, `INSTRUMENTS`, `memory/*`, `sessions/MANIFEST`, `captures/*`) are edited in place to prevent Gate A duplicate titles.
- **Clean mutable templates tracked in Git:** `memory/`, `sessions/`, and `captures/` ship clean canonical templates (zero personal secrets) and are excluded from `MANIFEST.sha256` so live working state never breaks protocol integrity checks.

## Directory Layout
```text
4ndr0meda-gdrive/
├── PROTOCOL.md                 # Engagement Protocol v1.5 + Drive Substrate Addendum (A13-GDRIVE)
├── GENESIS.md                  # Append-only genesis block (Block 0–2)
├── PIN-CHAIN.md                # Anchor registry (A13-GDRIVE, A13-UPSTREAM, A14-DRIVE-SEED)
├── WITNESS-CORE.md             # Paper-2 v1.7 operational distillate (max 1 page)
├── INSTRUMENTS.md              # §13 surface & tool register
├── MANIFEST.md                 # Drive custody ledger template
├── MANIFEST.sha256             # Self-stamping SHA-256 manifest for protocol/tooling tree
├── docs/
│   ├── TRANSMISSION-WRAPPER.md # Official AFT-1/AFT-2 transmission wrappers
│   ├── architecture.md
│   ├── index.md
│   └── verification.md
├── memory/                     # Clean working-state templates (no personal secrets)
├── sessions/                   # Session archive manifest template
├── captures/                   # Initial C2-000-GENESIS capture template
├── prompts/                    # Resurrection, reconciliation, adjudication, handoff prompts
├── reference/                  # Lineage bundle & reference index
├── runbooks/                   # Runbook & threat model
├── templates/                  # State echo template
├── tools/                      # manifest.py, pinchain.py, reconcile.py, state_echo.py, exporter-forge/
└── assets/                     # 4NDR0MEDA glyphs & hero banners
```

## Local Verification
```sh
python3 tools/manifest.py verify
python3 tools/pinchain.py verify --local
```

## Upstream Lineage
- Protocol & tooling: `4ndr0666/4ndr0meda` @ `14ac9b074cf9f63b3df6a559bbaa4b8c8e3a118f` (upstream `PROTOCOL.md` SHA-256 `34fdbf9879cd07cefd2ffbc5bd304443d255f199bc971c3a2a476876bb3c516d`)
- Working-memory schema: `4ndr0666/neon_working_memory` @ `55569f593591fb34d94ce2be081ea4e3a16b17ea`
