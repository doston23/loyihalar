#!/bin/bash
# sh.sh eni ustun vaqtlar... : ikki jarayonda kadr oladi, varaq yasaydi
w=$1; c=$2; shift 2; rm -f st/a*.jpg; a=(); b=(); i=0; for t in "$@"; do ((i++%2)) && b+=($t) || a+=($t); done
timeout 115 node s.cjs $w st/a "${a[@]}" & timeout 115 node s.cjs $w st/a "${b[@]}" & wait
l=(); for t in "$@"; do [ -f st/a$t.jpg ] && l+=(-label $t st/a$t.jpg); done; montage "${l[@]}" -tile ${c}x -geometry ${GW:-360}x+4+4 st/m.jpg
