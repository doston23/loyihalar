#!/bin/bash
# bash qur.sh <ish papkasi: node_modules ichida three va esbuild>  -> kran.html
set -e; cd "$(dirname "$0")"
NODE_PATH="$1/node_modules" "$1/node_modules/.bin/esbuild" kran.js --bundle --minify --log-level=error --outfile="$1/kran.min.js"
{ echo '<!DOCTYPE html><meta charset="utf-8"><body style="margin:0"><script>window.PHOTO="data:image/jpeg;base64,'$(base64 -w0 modul.jpg)'"</script><script>'; cat "$1/kran.min.js"; echo '</script></body>'; } > "$1/kran.html"
