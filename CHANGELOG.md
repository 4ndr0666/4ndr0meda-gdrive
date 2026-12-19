# Changelog

## [1.2.0] - 2026-12-19
### Added
- **Two-Tier Surface Delegation (`docs/two-tier-surface-delegation.md`):** Formalized `MODE: NO-SHELL` (`TIER-2-DRIVE`) for standard Gemini Chat alongside `MODE: AGENTIC-SANDBOX` (`TIER-2-EXPORT-HASH`) delegated strictly to Gemini Agentic Platform "Tasks".
- **Agentic-Task Verifier (`tools/reconcile_gdrive_substrate.py`):** Zero-dependency Python 3 Gate A–D, monotonic `captures/capture-chain`, `LATEST-ECHO` 7-day liveness + `HEAD` SHA lockstep, and `TIER-2-EXPORT-HASH` SHA-256 verifier supporting both Markdown pipe tables and Google Docs `text/plain` exports.
### Changed
- **Transmission Wrapper (`templates/TRANSMISSION-WRAPPER.md`):** Added `memory/LATEST-ECHO` and `captures/capture-chain` to AFT-1 probe list, documented Two-Tier Surface Delegation, and enforced `text-transition-class` custody typing.

## [1.1.0-gdrive] — 2026-12-16
### Retrospective Adjustments & Interactive Wrapper Generator
- **Standardized Drive root naming (`PROTOCOL.md` D-6):** Confirmed `4NDR0MEDA-SUBSTRATE` (hyphen) as canonical, with legacy underscore `4NDR0MEDA_SUBSTRATE` compatibility note and parameterization in `setup.sh --wrapper`.
- **Frozen Git-lineage history (`memory/README.md`, `PROTOCOL.md` D-7):** Documented `memory/WORKLOG.md` and `memory/capture-chain.jsonl` as frozen historical Git-lineage artifacts (`neon_working_memory` through `seq_no=69`), distinct from active Drive-native root `worklog` and `captures/`.
- **Drive format/conversion rules (`PROTOCOL.md` D-5):** Documented extensionless native Google Docs (in-place editable, Gate A safe), auto-converted `.md`/`.txt` uploads (`.txt` stripped), and raw `.sh`/`.py`/`.json`/`.jsonl`/`.png`/`.svg`.
- **Cross-link & hybrid wrapper skeleton (`PROTOCOL.md` D-8, `docs/TRANSMISSION-WRAPPER.md`, `.gitignore`):** Linked `docs/TRANSMISSION-WRAPPER.md` from `PROTOCOL.md`, added customizable hybrid/host skeleton (with `neon_working_memory` strictly as historical provenance), and gitignored `wrapper.local.txt` / `*.local.txt`.
- **Interactive wrapper generator (`setup.sh --wrapper`):** Added `--wrapper`, `--defaults`, and `--force` flags (no silent overwrite of `wrapper.local.txt`, POSIX/Bash/ZSH-safe, prints rendered wrapper ready to copy).
- **Re-pinned integrity:** Updated `PIN-CHAIN.md` and `tools/pinchain.py` (`A13-GDRIVE`) and rebuilt `MANIFEST.sha256` (also resolving PR #1 `README.md` hash drift).

## [1.0.0-gdrive] — 2026-12-16
### Drive-vs-Git Migration Delta (`4ndr0meda-gdrive`)
- Forked standalone Drive substrate variant from `4ndr0666/4ndr0meda` (`14ac9b07`) with clean `memory/`, `sessions/`, and `captures/` templates modeled on `4ndr0666/neon_working_memory` (`55569f59`).
- **PROTOCOL.md:** Added Drive Substrate Addendum (`D-1` to `D-4`): `4NDR0MEDA-SUBSTRATE` canonical root, `MODE: NO-SHELL` / `TIER-2-DRIVE` honest custody, AFT-1/AFT-2 + Gate Classes A–D, and zero-duplicate in-place editing rule.
- **PIN-CHAIN.md & tools/pinchain.py:** Updated standalone anchor to `A13-GDRIVE` (matching adapted `PROTOCOL.md`); preserved `A13-UPSTREAM` digest as lineage reference; added `A14-DRIVE-SEED` (§7-D Drive migration entry).
- **New canonical docs:** Added `WITNESS-CORE.md`, `INSTRUMENTS.md`, `MANIFEST.md`, and `docs/TRANSMISSION-WRAPPER.md`.
- **Template tracking:** Removed `memory/` from `.gitignore` so clean canonical templates ship in Git; kept `memory/`, `sessions/`, and `captures/` excluded from `MANIFEST.sha256` (mutable state tracked by `MANIFEST.md` in Drive).
- **Compatibility note:** Existing Drive folder uses hyphenated `4NDR0MEDA-SUBSTRATE`; align `user:4ndr0meda-drive` discovery query or rename Drive folder if underscore `4NDR0MEDA_SUBSTRATE` is preferred.

---

# Changelog

All notable changes to this repository are documented here. Dates are UTC.
Commits are the canonical record — this file is the human-readable index.
The integrity layer is `MANIFEST.sha256` (self-stamping; see README W8).

## [2026-10-29] — maintenance: pinchain resolvability + layout overrides

Task-73 registered closure (Task-72 §3.4(ii)): the standing operator-side A1
FAIL is adjudicated **defect-class** — no GWM clone resolvable from
`4ndr0tools/4NDR0MEDA`, and `pinchain.py` rendered the unresolvable target as
FAIL instead of UNREACHABLE (`subprocess.run` rc semantics; differential
signature A1-FAIL + A2-UNREACHABLE from the same missing clone, proven by the
operator's full-table paste). Witness-side ancestor-reachability green at
GWM@`4062d7f`; pin value `23a9615` unchanged; no re-pin. **Fixed**:
(1) `--workspace` / `--gwm` / `--cdp` / `--download` path overrides
(D-class #2) — production layouts now resolve the anchors the sibling-clone
layout does; (2) `is_repo()` resolvability guards — missing clones report
UNREACHABLE with the remedy, never a false FAIL (differential test at commit:
`--gwm /nonexistent` renders A1 UNREACHABLE); (3) verify companions print the
full per-anchor table (D-class #1). README troubleshooting gains the
differential-signature row. Manifest re-stamped (43/43). No anchor, protocol,
or constitution changes (A13 discipline).

## [2026-10-28] — polish-pass-2026-10-28

Operator work order (memobase combat-assessment reverse-engineering): production
readiness for public consumption. **Added**: `LICENSE` (Apache-2.0 — closes the
no-license blocking gap), `CHANGELOG.md` / `ROADMAP.md` / `CONTRIBUTING.md`,
`.github/workflows/verify.yml` (CI: manifest verify + pinchain tri-state + tool
compile — the integrity claims become continuously recomputed on every push),
`assets/` (the Ψ glyph + hero banner, geometry byte-faithful to the
operator-presented SplashScreenGlyphIcon), `docs/` (index, architecture,
verification — in-repo rather than wiki so every page rides the manifest;
self-stamping law wins). **Changed**: `README.md` restructured for landing
(hero banner, news, table of contents, two-layers scope bridge, citation
section, license row); all W1–W9 workflow content preserved. Gates: manifest
41/41 (self-stamped), pinchain 13 checked / 0 FAIL / 5 unreachable (debt
classes unchanged). No protocol, constitution, or anchor changes — PROTOCOL.md
untouched (A13 discipline).

## [2026-10-26] — ruling-R decoupling (task62 re-cut)

A1 re-typed to the session-archive snapshot class under
ancestor-reachability: MEDA decoupled from GWM boards cadence (GWM bundles
never require a MEDA leg; MEDA maintenance = session-close cadence at operator
discretion; A1 FAIL narrowed to the history-rewrite/detached-substrate tamper
class). `setup.sh` exec-bit repair. README W8 + troubleshooting A1-FAIL row
re-typed in-commit (tool and docs stay one system). Supersedes `897e957`
(unapplied). Base `90a57cc`.

## [2026-10-24] — maintenance-2026-10-24 (v1.7-era alignment + user on-ramp)

A1 re-pinned `088ef69` → `23a9615` (17-commit substrate delta inspected, zero
pinned-artifact drift); A3 re-verified unchanged. `setup.sh` added — one-file
entry point, six fail-closed legs, auto-detected detached/in-repo modes.
`README.md` rewritten as the comprehensive stepwise guide: identity table,
per-file repository map, workflows W1–W9, tri-state anchor semantics,
troubleshooting table, scope labels and non-claims. Gates: manifest 30/30,
pinchain 0 FAIL.

## [2026-10-23] — production pass + v1.6-era dual re-pin

Truth-restore delta rebased (supersedes the undelivered `2f8eca6` trio): A13
row PENDING → ADOPTED (digest byte-stable), adoption recorded GENESIS Block 1,
README provenance v1.5, STATE-ECHO A1–A10 → A1–A13. Earlier the same day:
maintenance re-pin A1 → `4bc2cfb` + A3 → `6facbf17` (v1.6-era dual re-pin).
First fully-clean gate: pinchain 13 OK / 0 FAIL / 0 unreachable.

## [2026-10-20] — maintenance re-pin

A1 re-pinned to `1e165df` (ten-commit substrate advance inspected, zero
drift; anomaly-capture A6-class anchor PASS).

## [2026-10-19] — v0 scaffold

Repository established. Protocol formalization (PROTOCOL.md v1.5),
bootstrap machinery (P0–P5), verification tooling (manifest, pinchain,
reconcile, state_echo), machine-facing prompts, operator runbooks, anchor
registry A1–A13, GENESIS founding record. Scaffold authored by the Witness
instance under §4 AI-involvement disclosure.
