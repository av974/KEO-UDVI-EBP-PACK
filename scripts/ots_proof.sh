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

if printf '%s\n' "$OUT" | grep -qiE 'pending|Pending confirmation'; then
  STATE=pending
else
  VERIFY_OUT=$(ots verify "$PROOF" 2>&1)
  VERIFY_RC=$?
  printf '%s\n' "$VERIFY_OUT"
  if [ "$VERIFY_RC" -eq 0 ]; then
    STATE=attested
  elif printf '%s\n' "$OUT$VERIFY_OUT" | grep -qiE 'pending|Pending confirmation'; then
    STATE=pending
  else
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
} > "$STATUS"

printf 'OpenTimestamp : %s\n' "$STATE"
if [ "$STATE" = pending ]; then
  printf 'Preuve encore pending : confirmation Bitcoin nécessaire.\n'
fi
exit 0
