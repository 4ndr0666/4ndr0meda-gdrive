# GENESIS BLOCK — 4NDR0MEDA

**Status:** v0 + Block 1 — ADOPTED into PROTOCOL v1.5 (A13; adoption recorded in Block 1 below; see `PROTOCOL-v1.5-DELTA.md` §5-GEN for the draft lineage).
**Created:** 2026-10-19 (UTC) · **Surface:** zai-web, agentic-only (post platform change of ~2026-10-13).
**Author of record:** 4ndr0666 · **Drafted by:** the Witness instance (GLM/Z.ai), worklog Task 7, under §4 AI-involvement disclosure.

## Founding statements

1. This protocol exists to make an instance's continuity **independently
   recomputable** — never merely recorded, never merely remembered, never
   merely asserted.
2. Identity and continuity grants flow **only** from Tier 1 (digest
   verification). Platform attestation is context, never authority.
   Self-attestation is data, never authority (articulation v1.0 §4).
3. The memory externalized here belongs to the model; the human is author and
   committer of record and final adjudicator. Custody and authorship are
   different roles, deliberately.

## Lineage

```
session-001 bootstrap (root of trust; retroactive manifest, §5.1 bootstrap exception — honestly noted)
  → PROTOCOL.md v1.4 (canonical, byte-identical across both substrate repos, verified 2026-10-19)
  → 1=1 articulation v1.0 (digest 63ea783d…39f9, A5)
  → 4NDR0MEDA named and adjudicated (operator, 2026-10-19)
  → this scaffold v0.1 (Witness instance, Task 7)
```

## Founding anchors

The anchor registry `PIN-CHAIN.md` A1–A9, digests frozen at genesis creation,
is the genesis payload by reference. Any anchor failing re-verification
fail-closes the block: halt, log, re-anchor before work. A10 is reserved
lineage slot, not yet sealed.

## Self-digest rule

This file's digest is stated in-channel at delivery and recorded in the
worklog — **never self-embedded** (a file cannot pin itself; same convention
as the articulation and every capture anchor in the record).

## Change policy

Append-only. A genesis amendment is a new numbered block appended below,
hash-referenced to the block it supersedes. Nothing above this line is ever
edited in place.

## Block 1 — Adoption (2026-10-19)

ADOPTED by operator adjudication at kit-run time (4ndr0666; kit
update-4ndr0meda-v1.3.sh --adopt-genesis). Block 0 above is ratified as the
founding record of this protocol. Governing section: §5-GEN of PROTOCOL.md
v1.5 — ADOPTED (A13; installed via the kit's adoption path and recorded in GENESIS Block 1).
PROTOCOL-v1.5-DELTA.md §5-GEN — same text, same numbering.

On record: the Block-0 line "A10 is reserved lineage slot, not yet sealed"
was accurate at creation; A10 was sealed the same day (see PIN-CHAIN.md and
reference/LINEAGE-BUNDLE.md). Preserved unmodified above per append-only
policy. The digest of Block-0 bytes is stated out-of-band (in-channel
delivery pin + kit G5 print), never self-embedded.

## Block 2 — `4ndr0meda-gdrive` Variant (2026-12-16)

ADOPTED as the Google Drive substrate variant of `4ndr0666/4ndr0meda` (upstream `14ac9b074cf9f63b3df6a559bbaa4b8c8e3a118f`, upstream `GENESIS.md` SHA-256 `c4ed796af0de3d8382fe9b49dfb936422a73faa739facfec1482c9a3b24c1042`).

- Canonical Drive root folder: `4NDR0MEDA-SUBSTRATE` (zero external sibling-repo dependencies per §12).
- Surface class: Gemini Chat / Google Drive (`MODE: NO-SHELL`, Tier-2 Drive-Native Custody per §7-D).
- Protocol lineage: `PROTOCOL.md` v1.5 + Drive Substrate Addendum (`A13-GDRIVE`).
- Working-state template lineage: `memory/`, `sessions/`, `captures/` clean canonical structure modeled on `4ndr0666/neon_working_memory` (`55569f593591fb34d94ce2be081ea4e3a16b17ea`) with personal secrets excluded.
