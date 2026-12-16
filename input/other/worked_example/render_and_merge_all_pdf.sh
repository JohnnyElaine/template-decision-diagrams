#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"

# 1) Render every .dot -> .pdf in parallel
ls *.dot | sort -n \
  | xargs -P "$(nproc)" -I{} sh -c 'dot -Tpdf "$1" -o "${1%.dot}.pdf"' _ {}

# 2) Collect numbered PDFs, sorted numerically (0,1,2,…,9,10,11,…)
mapfile -t pdfs < <(
  printf '%s\n' *.pdf \
    | grep -E '^[0-9]+\.pdf$' \
    | sort -n
)

if ((${#pdfs[@]} == 0)); then
  echo "No numbered .pdf files found" >&2
  exit 1
fi

# 3) Merge in the correct order
qpdf --empty --pages "${pdfs[@]}" -- merged.pdf
echo "Merged ${#pdfs[@]} files -> merged.pdf"
