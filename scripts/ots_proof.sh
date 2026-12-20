#!/usr/bin/env bash
set -u

ROOT=${KEO_ROOT:-$(git rev-parse --show-toplevel 2>/dev/null || pwd)}
cd "$ROOT" || exit 1

MASTER=KEO-UDVI-EBP_maitre-master/KEO-UDVI-EBP_maitre-master/keo-udvi-ebp.md
MANIFEST=MANIFEST-ZIP.sha256
PROOF_DIR=ots-proofs
SUMS=$PROOF_DIR/SHA256SUMS
PROOF=$SUMS.ots
STATUS=$PROOF_DIR/STATUS.md

mkdir -p "$PROOF_DIR" || exit 1
sha256sum "$MASTER" "$MANIFEST" > "$SUMS" || exit 1

if [ -s "$PROOF" ]; then
  ACTION=upgrade
  OUT=$(ots upgrade "$PROOF" 2>&1)
  RC=$?
else
  ACTION=stamp
  OUT=$(ots stamp "$SUMS" 2>&1)
  RC=$?
fi
printf '%s\n' "$OUT"

if [ "$RC" -ne 0 ] && ! printf '%s\n' "$OUT" | grep -qiE 'pending|Pending confirmation'; then
  printf 'Erreur réelle OpenTimestamp\n' >&2
  exit "$RC"
fi

if [ ! -s "$PROOF" ]; then
  printf 'Preuve OpenTimestamp absente\n' >&2
  exit 1
fi

INFO_OUT=$(ots info "$PROOF" 2>&1)
INFO_RC=$?
if [ "$INFO_RC" -ne 0 ]; then
  printf '%s\n' "$INFO_OUT" >&2
  exit "$INFO_RC"
fi

STATE=
VERIFY_METHOD=
HEIGHT=$(printf '%s\n' "$INFO_OUT" | sed -n 's/.*BitcoinBlockHeaderAttestation(\([0-9][0-9]*\)).*/\1/p' | head -1)
EXPECTED_ROOT=$(printf '%s\n' "$INFO_OUT" | sed -n 's/.*Bitcoin block merkle root \([0-9a-f]\{64\}\).*/\1/p' | head -1)

if [ -n "$HEIGHT" ] && [ -n "$EXPECTED_ROOT" ]; then
  VERIFY_OUT=$(ots verify "$PROOF" 2>&1)
  VERIFY_RC=$?
  if [ "$VERIFY_RC" -eq 0 ]; then
    STATE=attested
    VERIFY_METHOD='ots verify'
  else
    BLOCK_HASH=$(curl -fsSL --max-time 30 "https://blockstream.info/api/block-height/$HEIGHT" 2>/dev/null) || BLOCK_HASH=
    ACTUAL_ROOT=
    if [ -n "$BLOCK_HASH" ]; then
      BLOCK_JSON=$(curl -fsSL --max-time 30 "https://blockstream.info/api/block/$BLOCK_HASH" 2>/dev/null) || BLOCK_JSON=
      if [ -n "$BLOCK_JSON" ]; then
        ACTUAL_ROOT=$(printf '%s' "$BLOCK_JSON" | python3 -c 'import json,sys; print(json.load(sys.stdin).get("merkle_root", ""))' 2>/dev/null) || ACTUAL_ROOT=
      fi
    fi
    if [ -n "$ACTUAL_ROOT" ] && [ "$ACTUAL_ROOT" = "$EXPECTED_ROOT" ]; then
      STATE=attested
      VERIFY_METHOD="Blockstream block $HEIGHT"
    else
      printf '%s\n' "$VERIFY_OUT" >&2
      printf 'Impossible de vérifier l’attestation Bitcoin\n' >&2
      exit 1
    fi
  fi
elif printf '%s\n' "$OUT$INFO_OUT" | grep -qiE 'pending|PendingAttestation|Pending confirmation'; then
  STATE=pending
  VERIFY_METHOD='attestation Bitcoin absente'
else
  VERIFY_OUT=$(ots verify "$PROOF" 2>&1)
  VERIFY_RC=$?
  if [ "$VERIFY_RC" -eq 0 ]; then
    STATE=attested
    VERIFY_METHOD='ots verify'
  elif printf '%s\n' "$OUT$INFO_OUT$VERIFY_OUT" | grep -qiE 'pending|PendingAttestation|Pending confirmation'; then
    STATE=pending
    VERIFY_METHOD='attestation Bitcoin absente'
  else
    printf '%s\n' "$VERIFY_OUT" >&2
    printf 'Erreur réelle OpenTimestamp lors de la vérification\n' >&2
    exit "$VERIFY_RC"
  fi
fi

COMMIT=$(git rev-parse --short HEAD 2>/dev/null || printf 'inconnu')
DATE=$(date -u +'%Y-%m-%dT%H:%M:%SZ')
{
  printf '# OpenTimestamp\n\n'
  printf -- '- Fichier : `%s`\n' "$PROOF"
  printf -- '- Date : %s\n' "$DATE"
  printf -- '- État : %s\n' "$STATE"
  printf -- '- Dernier commit : %s\n' "$COMMIT"
  printf -- '- Commande exécutée : `ots %s`\n' "$ACTION"
  printf -- '- Vérification : %s\n' "$VERIFY_METHOD"
} > "$STATUS"

printf 'OpenTimestamp : %s\n' "$STATE"
if [ "$STATE" = pending ]; then
  printf 'Preuve encore pending : confirmation Bitcoin nécessaire.\n'
fi
exit 0
