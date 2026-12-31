cd /tmp/claude-0/s/154332433481/scratchpad/qor; export TEZ=1; P=../bv/bin/python
for n in 1 2 3; do

for j in 0 1; do
 $P video.py bir 720 1280 18 $(seq -s, $((72+j)) 2 143)
 $P video.py faraa 720 1280 18 $(seq -s, $((144+j)) 2 191)
 $P video.py orqa 720 1280 18 $(seq -s, $((192+j)) 2 307)
done; done; echo TUGADI
