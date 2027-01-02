cd "$1"   # yetishmayotgan kadrlarni ikki jarayonda chiqaradi
[ -f f3/niqob_00.png ] || python3 code/sp2.py $1 niqob_00 720 1280 28 f3 > l22 2>&1
M() { python3 -c "
import os
L=dict(yomgir=22,orqa=21,old34=22,kapot=20,spark=22,qiya=22,chiroq=43,yon=22,truba=24)
Q=[f'{n}_{j:02d}' for n in L for j in range(L[n])]+['yomgir_10.5','orqa_10.5','fara_10.5']
M=[q for q in Q if not os.path.exists(f'f3/{q}.jpg')];print(','.join(M[$1::2]))"; }
A=$(M 0); B=$(M 1)
python3 code/sp2.py $1 $A 720 1280 28 f3 > l30 2>&1 &
python3 code/sp2.py $1 $B 720 1280 28 f3 > l31 2>&1 &
wait; echo TUGADI >> l30
