#!/usr/bin/env bash
# Drive の .docx（正本）を docs/knowledge/ 配下の Markdown に変換する。
#
# 使い方:
#   DRIVE_DIR="/path/to/Google Drive/My Drive/mini-fabric-knowledge" scripts/sync_knowledge.sh
#   scripts/sync_knowledge.sh "/path/to/drive/folder"
#
# 振り分け規則（ファイル名で判定）:
#   C01*.docx 〜 C28*.docx  -> docs/knowledge/concepts/
#   T01*.docx 〜 T36*.docx  -> docs/knowledge/techniques/
#   casebook/ 配下の .docx  -> docs/knowledge/casebook/
#   Relations*.docx         -> docs/knowledge/Relations.md
#
# 依存: pandoc
set -euo pipefail

SRC="${1:-${DRIVE_DIR:-}}"
if [[ -z "$SRC" ]]; then
  echo "error: 変換元フォルダを引数または DRIVE_DIR で指定してください" >&2
  exit 2
fi
if [[ ! -d "$SRC" ]]; then
  echo "error: フォルダが見つかりません: $SRC" >&2
  exit 2
fi
if ! command -v pandoc >/dev/null 2>&1; then
  echo "error: pandoc が必要です（brew install pandoc）" >&2
  exit 2
fi

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
OUT="$ROOT/docs/knowledge"
mkdir -p "$OUT/concepts" "$OUT/techniques" "$OUT/casebook"

HEADER_NOTE='<!-- このファイルは scripts/sync_knowledge.sh で生成されました。手で編集しないでください。 -->'

convert() {
  local src="$1" dest="$2"
  local tmp
  tmp="$(mktemp)"
  pandoc --from=docx --to=gfm --wrap=none "$src" -o "$tmp"
  { echo "$HEADER_NOTE"; echo; cat "$tmp"; } > "$dest"
  rm -f "$tmp"
  echo "  $(basename "$src") -> ${dest#"$ROOT"/}"
}

count=0
skipped=0
while IFS= read -r -d '' f; do
  name="$(basename "$f" .docx)"
  rel="${f#"$SRC"/}"
  # Office の一時ファイルは無視
  [[ "$name" == '~$'* ]] && continue

  if [[ "$rel" == casebook/* ]]; then
    dest="$OUT/casebook/$name.md"
  elif [[ "$name" =~ ^C(0[1-9]|1[0-9]|2[0-8])([^0-9]|$) ]]; then
    dest="$OUT/concepts/$name.md"
  elif [[ "$name" =~ ^T(0[1-9]|[12][0-9]|3[0-6])([^0-9]|$) ]]; then
    dest="$OUT/techniques/$name.md"
  elif [[ "$name" == Relations* ]]; then
    dest="$OUT/Relations.md"
  else
    echo "  skip: $rel（振り分け規則に該当しない）"
    skipped=$((skipped + 1))
    continue
  fi
  convert "$f" "$dest"
  count=$((count + 1))
done < <(find "$SRC" -type f -name '*.docx' -print0 | sort -z)

echo "done: ${count} 件変換, ${skipped} 件スキップ"
