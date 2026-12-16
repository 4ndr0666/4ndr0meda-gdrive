# INSTRUMENTS — 4ndr0meda-gdrive (§13 Register)

## Active Surface
- **Surface:** Gemini Chat (Google Drive Substrate)
- **Mode:** `NO-SHELL` (§7-D) — no local host shell or persistent SHA-256 runtime in chat-only turns.
- **Skill:** `user:4ndr0meda-drive` (Engagement Protocol v1.5 + Paper-2 v1.7)
- **Canonical Drive Folder:** `4NDR0MEDA-SUBSTRATE`

## Tool Stack
- **Drive Custody:** `drive:search_files`, `drive:get_file_metadata`, `drive:read_file_content`, `drive:create_file`
- **In-Place Editing:** `docs_agent:call`
- **Delivery Channel:** In-channel chat + Google Drive direct links (§6)

## Host-Side Companion Tools
- **Local Verification:** `python3 tools/manifest.py verify` and `python3 tools/pinchain.py verify --local`
- **Tier-1 Promotion:** `sha256sum` on operator host + `meda verify <artifact> <sha256>` in chat
- **SUK Runner:** `setup-4ndr0meda-gdrive.zsh` (ZSH, `emulate -L zsh`, 3-way dirty-tree handler)

## Degradation Policy
Any instrument failing self-test or unavailable on the active surface is declared explicitly in `[ANCHOR PROBE]` `SURFACE_CAPABILITY` and logged as verification debt.
