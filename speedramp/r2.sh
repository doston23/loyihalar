cd "$1"
A="223,224,$(seq -s, 0 2 63),$(seq -s, 86 2 109),$(seq -s, 126 2 222)"
B="$(seq -s, 1 2 63),$(seq -s, 87 2 109),$(seq -s, 127 2 222)"
python3 code/sp2.py $1 $A 720 1280 28 f2 > l20 2>&1 &
python3 code/sp2.py $1 $B 720 1280 28 f2 > l21 2>&1 &
wait; echo TUGADI >> l20
