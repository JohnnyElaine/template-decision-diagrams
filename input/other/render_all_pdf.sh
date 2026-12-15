ls *.dot | xargs -P "$(nproc)" -I{} sh -c 'dot -Tpdf "$1" -o "${1%.dot}.pdf"' _ {}
