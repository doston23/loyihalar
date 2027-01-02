cd "$1"
# yetishmayotgan kadrlar ikki jarayonga bo'linadi; fon va qirqim (223,224) alohida
[ -f f2/x224.png ] || python3 code/sp2.py $1 223,224 720 1280 28 f2 > l22 2>&1
M() { python3 -c "import os;M=[i for i in range(223) if not os.path.exists(f'f2/{i:03d}.jpg')];print(','.join(map(str,M[$1::2])))"; }
A=$(M 0); B=$(M 1)
python3 code/sp2.py $1 $A 720 1280 28 f2 > l20 2>&1 &
python3 code/sp2.py $1 $B 720 1280 28 f2 > l21 2>&1 &
wait; echo TUGADI >> l20
