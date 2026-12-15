#!/bin/bash
# Snapshot the shared data store before anything that can delete or
# overwrite cells (regenerate.py, the monthly update, a census run).
#
#   scripts/backup_store.sh [label]
#
# Writes $AIRD_BACKUP_DIR/<UTC stamp>_<label>/ (default
# ~/devel/ai-rd-analysis-data-backups). Unchanged files are hard-linked to
# the previous snapshot (rsync --link-dest), so a snapshot costs only the
# files that changed since; the pipeline rewrites the live store, never a
# snapshot, so the links are safe. The newest $AIRD_BACKUP_KEEP snapshots
# (default 5) are kept.
#
# If $AIRD_BACKUP_REMOTE names a directory (e.g. a synced cloud-drive
# folder), the snapshot is also written there as one .tar.zst archive with
# a .sha256 beside it, verified after the copy.
set -euo pipefail

STORE="${AIRD_DATA_DIR:-$HOME/devel/ai-rd-analysis-data}"
DEST="${AIRD_BACKUP_DIR:-$HOME/devel/ai-rd-analysis-data-backups}"
KEEP="${AIRD_BACKUP_KEEP:-5}"
LABEL="${1:-manual}"
STAMP="$(date -u +%Y-%m-%dT%H%M%SZ)"
NAME="${STAMP}_${LABEL}"

[ -d "$STORE" ] || { echo "no data store at $STORE" >&2; exit 1; }
mkdir -p "$DEST"

# Snapshot directories sort by their UTC stamp prefix.
PREV="$(find "$DEST" -mindepth 1 -maxdepth 1 -type d -name '20*' | sort | tail -n 1)"
if [ -n "$PREV" ]; then
    rsync -a --link-dest="$PREV" "$STORE/" "$DEST/$NAME/"
else
    rsync -a "$STORE/" "$DEST/$NAME/"
fi

# A snapshot that does not match the live store is not a backup.
DIFFS="$(rsync -anc --delete "$STORE/" "$DEST/$NAME/" | grep -cv '^$' || true)"
if [ "$DIFFS" != "0" ]; then
    echo "snapshot $DEST/$NAME differs from the store ($DIFFS entries)" >&2
    exit 1
fi
FILES="$(find "$DEST/$NAME" -type f | wc -l | tr -d ' ')"
echo "snapshot: $DEST/$NAME ($FILES files)"

if [ -n "${AIRD_BACKUP_REMOTE:-}" ]; then
    mkdir -p "$AIRD_BACKUP_REMOTE"
    ARCHIVE="$DEST/$NAME.tar.zst"
    tar -C "$DEST" -cf - "$NAME" | zstd -T0 -10 -q -o "$ARCHIVE"
    zstd -t -q "$ARCHIVE"
    (cd "$DEST" && shasum -a 256 "$NAME.tar.zst" > "$NAME.tar.zst.sha256")
    cp "$ARCHIVE" "$DEST/$NAME.tar.zst.sha256" "$AIRD_BACKUP_REMOTE/"
    (cd "$AIRD_BACKUP_REMOTE" && shasum -a 256 -c "$NAME.tar.zst.sha256")
    rm -f "$ARCHIVE" "$DEST/$NAME.tar.zst.sha256"
    echo "remote archive: $AIRD_BACKUP_REMOTE/$NAME.tar.zst"
fi

# Prune the oldest snapshots beyond KEEP.
TOTAL="$(find "$DEST" -mindepth 1 -maxdepth 1 -type d -name '20*' | wc -l | tr -d ' ')"
if [ "$TOTAL" -gt "$KEEP" ]; then
    find "$DEST" -mindepth 1 -maxdepth 1 -type d -name '20*' | sort \
        | head -n "$((TOTAL - KEEP))" \
        | while read -r old; do
            rm -rf "$old"
            echo "pruned: $old"
        done
fi
