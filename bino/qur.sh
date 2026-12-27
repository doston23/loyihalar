#!/bin/bash
# sahna.html ni yig'adi (three va esbuild: $1/node_modules)
set -e; cd "$(dirname "$0")"
NODE_PATH="$1/node_modules" "$1/node_modules/.bin/esbuild" sahna.js --bundle --minify --log-level=error --outfile="$1/s.js"
{ echo '<!DOCTYPE html><meta charset="utf-8"><body style="margin:0"><script>window.PHOTO="data:image/jpeg;base64,'$(base64 -w0 bino.jpg)'"</script><script>'; cat "$1/s.js"; echo '</script></body>'; } > "$1/sahna.html"
