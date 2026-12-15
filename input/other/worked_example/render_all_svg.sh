ls *.dot | xargs -P "$(nproc)" -I{} sh -c 'dot -Tsvg "$1" -o "${1%.dot}.svg"' _ {}
