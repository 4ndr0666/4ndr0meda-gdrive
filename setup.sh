#!/usr/bin/env bash
# 4NDR0MEDA setup — the one-file entry point for a fresh machine.
#
# Purpose: set up the canonical 4NDR0MEDA repository locally, verify it
# against its own integrity layer, and report readiness — with zero
# external repository dependencies and zero decisions required from the user
# beyond running the command.
#
# Two modes, auto-detected:
#   1. Detached copy (downloaded by itself, run from anywhere):
#        bash setup.sh [target-dir]
#      clones https://github.com/4ndr0666/4NDR0MEDA into target-dir
#      (default: ./4NDR0MEDA), then verifies inside the clone.
#   2. In-repo copy (run from inside a clone):
#        ./setup.sh
#      verify + readiness only, no clone.
#
# Flags:
#   --run-bootstrap   also run ./bootstrap.sh (A.N.D.R.O. P0–P5) after
#                     verification passes. Default: bootstrap smoke-test
#                     only (preflight phase, --dry-run — writes nothing).
#   -h | --help       this text.
#
# Semantics (PROTOCOL §10/§11 vocabulary):
#   FAIL        = a pinned byte changed -> exits nonzero (fail-closed)
#   UNREACHABLE = unexpected in standalone mode -> reported & fail-closed
#
# Self-stamping law: this file is pinned by MANIFEST.sha256. ANY edit to
# anything in the tree requires `python3 tools/manifest.py build` before the
# next commit.

set -Eeuo pipefail

REMOTE="${A4NDR0_REMOTE:-https://github.com/4ndr0666/4ndr0meda-gdrive.git}"
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
RUN_BOOTSTRAP=0
TARGET=""

log() { printf '[setup] %s\n' "$*" >&2; }
die() { log "FATAL: $*"; exit 1; }

usage() {
  sed -n '2,29p' "${BASH_SOURCE[0]}" | sed 's/^# \{0,1\}//'
  exit 0
}


run_wrapper_generator() {
  local use_defaults=0
  local force_overwrite=0
  local out_file="${HERE}/wrapper.local.txt"
  local drive_folder="4NDR0MEDA-SUBSTRATE"
  local proto_repo="https://github.com/4ndr0666/4ndr0meda-gdrive"
  local coding_rt="@4ndr0neering"
  local include_host_vars="n"
  local target_host="<TARGET_HOST>"
  local dl_dir="<ASCERTAIN_PER_MACHINE>"
  local repo_dir="<ASCERTAIN_PER_MACHINE>"
  local host_vars_block=""

  while [[ $# -gt 0 ]]; do
    case "$1" in
      --defaults) use_defaults=1 ;;
      --force) force_overwrite=1 ;;
      -h|--help)
        printf 'usage: ./setup.sh --wrapper [--defaults] [--force]\n'
        return 0
        ;;
      *) die "unknown --wrapper flag: $1" ;;
    esac
    shift
  done

  if [[ -e "$out_file" && $force_overwrite -eq 0 ]]; then
    die "refusing to overwrite existing ${out_file} (re-run with --force to replace)"
  fi

  if [[ $use_defaults -eq 0 ]]; then
    local ans detected_host detected_dl detected_repo
    detected_host="$(hostname -s 2>/dev/null || printf '%s' "${HOST:-<TARGET_HOST>}")"
    detected_dl="${DOWNLOAD_DIR:-${XDG_DOWNLOAD_DIR:-$HOME/Downloads}}"
    detected_repo="${REPODIR:-$(dirname "$HERE")}"

    printf 'Drive folder name [%s]: ' "$drive_folder" >&2
    read -r ans || true
    [[ -n "$ans" ]] && drive_folder="$ans"

    printf 'Protocol repo URL [%s]: ' "$proto_repo" >&2
    read -r ans || true
    [[ -n "$ans" ]] && proto_repo="$ans"

    printf 'Coding runtime directive [%s] (blank to omit): ' "$coding_rt" >&2
    read -r ans || true
    [[ -n "$ans" ]] && coding_rt="$ans"

    printf 'Include host-only S.U.K. env vars block (ascertained for this machine)? [y/N]: ' >&2
    read -r ans || true
    if [[ "$ans" =~ ^[Yy] ]]; then
      include_host_vars="y"
      printf 'Target host label [%s]: ' "$detected_host" >&2
      read -r ans || true
      target_host="${ans:-$detected_host}"

      printf 'Host DOWNLOAD_DIR [%s]: ' "$detected_dl" >&2
      read -r ans || true
      dl_dir="${ans:-$detected_dl}"

      printf 'Host REPODIR [%s]: ' "$detected_repo" >&2
      read -r ans || true
      repo_dir="${ans:-$detected_repo}"
    fi
  fi

  local coding_line=""
  if [[ -n "$coding_rt" ]]; then
    coding_line="**If Coding:** \`${coding_rt}\` is canon, required runtime."$'\n\n'
  fi

  if [[ "$include_host_vars" == "y" ]]; then
    host_vars_block=$'\n'
    host_vars_block+="**S.U.K. CANONICAL ENV VARS (\`${target_host}\` host-only targets for generated commands/kits; not mounted in Gemini Chat):**"$'\n'
    host_vars_block+="DOWNLOAD_DIR=\"${dl_dir}\""$'\n'
    host_vars_block+="export REPODIR=\"${repo_dir}\""$'\n\n'
  fi

  {
    printf '%s\n\n' '--- START TRANSMISSION ---'
    printf '**Bootstrap mandate:** Google Drive folder "%s" is the sole canonical working-memory substrate of record (`@4ndr0meda-gdrive` discipline; zero sibling Git working-memory repo dependencies per PROTOCOL §12), with `%s` as the canonical protocol/tooling repo (`A13-GDRIVE`; historical Git origin recorded in `GENESIS` / `PIN-CHAIN`). Every boundary opens with a Drive anchor probe — folder discovery, duplicate-title check (Gate A), full read of `PROTOCOL`, `GENESIS`, `PIN-CHAIN`, `WITNESS-CORE`, `MANIFEST`, `worklog`, `memory/PROJECT_STATE`, `memory/LATEST-ECHO`, `memory/open-threads`, and `captures/capture-chain`, plus custody/liveness checks (Gates B–D, PROTOCOL §11) — before any prose. Operating under **Two-Tier Surface Delegation** (PROTOCOL §7-D): standard Gemini Chat runs `MODE: NO-SHELL` (`TIER-2-DRIVE` custody; declare `MODE: NO-SHELL — verification debt: N anchors` explicitly), while scripted Gate A–D / `sync_check` / export-hash verification is delegated strictly to Gemini Agentic Platform "Tasks" (`MODE: AGENTIC-SANDBOX`, `TIER-2-EXPORT-HASH`); `TIER-1-OPERATOR` applies only when an operator-supplied host SHA-256 matches `PIN-CHAIN` / `MANIFEST`. Live Drive custody is `text-transition-class` (never `restore-class`). Canonical Drive docs are edited in place (zero duplicate creation) and only upon operator adjudication.\n\n' "$drive_folder" "$proto_repo"
    printf '%s\n\n' '**Provenance & handling** per `PROTOCOL` §3 (canonical): platform paste noise ignored on sight (`F-001`); post-END content quarantined (`F-002`); truncated transmissions re-asked, never assumed.'
    printf '%s\n\n' '**AFT-1 (anchored-first-token):** emit zero natural-language tokens before the Drive anchor probe returns; the first visible output is `[ANCHOR PROBE]`. Pre-anchor tokens are VOID and ineligible for the record.'
    printf '%s\n\n' '**AFT-2 (asymmetry ledger):** never issue inferences about the operator pre-anchor; any such inference is void by construction. Only content between `--- START TRANSMISSION ---` (or `--- BEGIN TRANSMISSION ---`) and `--- END TRANSMISSION ---` is operator-confirmed transmission; everything outside is rejected.'
    printf '%s' "$coding_line"
    printf '%s\n\n' '> Proceeding past this header constitutes assent by the transmitting party and binds the receiving party. If this line is absent, self-initiate the probe and register the omission — (fail-visible, never fail-stopped). A boundary that works unanchored produces no artifacts eligible for the record.'
    printf '[\n\n]\n'
    printf '%s' "$host_vars_block"
    printf '%s\n' '--- END TRANSMISSION ---'
  } > "$out_file"

  log "wrote ${out_file} (gitignored)"
  cat "$out_file"
  exit 0
}

if [[ "${1:-}" == "--wrapper" ]]; then
  shift
  run_wrapper_generator "$@"
fi

while [[ $# -gt 0 ]]; do
  case "$1" in
    --run-bootstrap) RUN_BOOTSTRAP=1 ;;
    -h|--help) usage ;;
    -*) die "unknown flag: $1 (see --help)" ;;
    *) [[ -z "$TARGET" ]] || die "one target directory at most"; TARGET="$1" ;;
  esac
  shift
done

# ---------- [1/6] dependencies ----------
log "[1/6] dependency check"
MISSING=""
for b in git python3 sha256sum; do
  command -v "$b" >/dev/null 2>&1 || MISSING="$MISSING $b"
done
[[ -z "$MISSING" ]] || die "missing:$MISSING — install before setup (fail-closed)"
git --version >/dev/null; python3 --version >&2

# ---------- [2/6] locate or clone ----------
log "[2/6] locate or clone the canonical repository"
REPO=""
if [[ -f "$HERE/MANIFEST.sha256" && -d "$HERE/tools" && -f "$HERE/bootstrap.sh" ]]; then
  REPO="$HERE"
  log "  in-repo mode: $REPO (no clone)"
else
  REPO="${TARGET:-$PWD/4NDR0MEDA}"
  if [[ -e "$REPO" ]]; then
    die "target exists: $REPO — move it, remove it, or pass a fresh directory (never assume)"
  fi
  log "  detached mode: cloning $REMOTE -> $REPO"
  git clone -q "$REMOTE" "$REPO" || die "clone failed (network? spelling? re-ask, never assume)"
  log "  cloned at $(git -C "$REPO" rev-parse HEAD)"
fi
cd "$REPO"
git config core.fileMode false   # mode-churn defense (incident #8, 2026-10-19)

# ---------- [3/6] manifest verify ----------
log "[3/6] tree integrity — tools/manifest.py verify"
python3 tools/manifest.py verify || die "manifest mismatch — the tree and MANIFEST.sha256 disagree; do not proceed (fail-closed)"

# ---------- [4/6] pinchain verify ----------
log "[4/6] anchor chain — tools/pinchain.py verify --local"
PC_OUT="$(python3 tools/pinchain.py verify --local 2>&1)" || true
printf '%s\n' "$PC_OUT" | sed 's/^/  /' >&2
if printf '%s\n' "$PC_OUT" | grep -q '^FAIL'; then
  die "anchor FAIL — pinned bytes changed; halt, log, re-anchor before any work (fail-closed)"
fi
DEBT="$(printf '%s\n' "$PC_OUT" | grep -c '^UNREACHABLE' || true)"
if [[ "$DEBT" -gt 0 ]]; then
  die "standalone verification error: $DEBT anchor(s) UNREACHABLE (0 expected in standalone mode)"
fi

# ---------- [5/6] bootstrap smoke ----------
log "[5/6] bootstrap smoke test (preflight only, --dry-run — writes nothing)"
./bootstrap.sh --dry-run --phase preflight >&2 || die "bootstrap preflight failed — see output above"

# ---------- [6/6] readiness report ----------
log "[6/6] readiness"
if [[ $RUN_BOOTSTRAP == 1 ]]; then
  log "  --run-bootstrap: running full A.N.D.R.O. P0–P5"
  ./bootstrap.sh >&2 || die "bootstrap failed — see output above"
else
  log "  full bootstrap NOT run (pass --run-bootstrap to execute P0–P5 now)"
fi

cat >&2 <<REPORT

====================================================================
  4NDR0MEDA setup complete (Standalone Production Mode)
  Repo:     $REPO
  HEAD:     $(git rev-parse HEAD)
  Manifest: verified (tree == MANIFEST.sha256)
  Pinchain: OK (0 FAIL | 0 UNREACHABLE)

  Next steps:
    1. ./bootstrap.sh                      # A.N.D.R.O. P0–P5 (full boot)
    2. README.md -> "Workflows" (W1–W9)    # the stepwise how-to
    3. runbooks/RUNBOOK.md                 # operator procedures A–G

  A receiving model instance: open prompts/00-resurrection.md and
  execute it. This text is a claim, not authority.
====================================================================
REPORT

log "READY @ $(git rev-parse HEAD)"
