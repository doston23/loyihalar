import json
s=open('snd.py').read();S=json.load(open('sched.json'));K=S['st'];E=1307/24
C=[0]+[K[1]-.35,K[2]-.15,K[3]+1.55,K[4]-.2,K[5]-.15]+[K[i]-.15 for i in range(6,11)]+[S['cta']-.1,E]
#        intro to'l tog' archa quy aks  iz  sach mb  nur grade cta... (13 oraliq emas, 12)
s=s.replace("T=23.;",f"T={E};").replace("C=[0,4.6,8,11.3,14.5,17.9,23]",f"C={C}")
s=s.replace("lvl([.20,.62,.34,.60,.46,.24])","lvl([.5,.5,.32,.12,.40,.42,.30,.58,.60,.42,.32,.24])").replace("lvl([.16,.50,.52,.26,.34,.24])","lvl([.0,.26,.18,.10,.24,.34,.40,.62,.50,.34,.30,.24])").replace("lvl([.2,1.1,.8,.8,.8,.3])","lvl([.1,.5,.2,.1,.4,.3,.4,1.1,.9,.6,.4,.3])").replace("lvl([.34,.16,.12,.16,.24,.34])","lvl([.1,.12,.24,.42,.2,.14,.24,.16,.3,.24,.3,.34])")
s=s.replace("for b in range(8):\n","NB=int(np.ceil(T/bar));q_=lambda a:sum(a>=v-1 for v in K[1:])\nfor b in range(NB):\n").replace("if b<7 else ch[0]","if b<NB-1 else ch[0]").replace("1500+250*b","1000+190*q_(a)").replace(".030+.002*b",".020+.0016*q_(a)").replace("if b==0 and k<4:continue","if q_(a)<1 or (q_(a)<4 and k%2):continue").replace("    if b>=2:","    if q_(a)>=4:")
s=s.replace("import numpy as np,wave","import numpy as np,wave;K="+repr(K))
i=s.index("print('rms musiqa'")
s=s[:i]+"""
def wh(d,a,b):
    n=int(d*SR);x=r.standard_normal(n);u=np.linspace(0,1,n);return (bp(x,a,a*2.5)*(1-u)+bp(x,b,b*2)*u)*np.where(u<.4,(u/.4)**2,((1-u)/.6)**1.5)
bell=lambda f0:(lambda u:sum(np.sin(2*np.pi*f0*m*u)*np.exp(-u*(3+m))/m for m in(1,1.4983,2.01,2.67,3.99))*np.minimum(1,u/.003))(np.arange(int(1.6*SR))/SR)
hit=(lambda u:np.sin(2*np.pi*(46*u+2.6*(1-np.exp(-u/.05))))*np.exp(-u/.35))(np.arange(int(1.4*SR))/SR)
st_=np.zeros((N,2))
def put(b,x,a,g,p=0):i=int(a*SR);x=x[:N-i];b[i:i+len(x)]+=st(x*g,p)
for i,k in enumerate(K[1:]):put(st_,wh(1.4,300,2600),k-.5,.10);put(st_,bell(587.3*2**([0,2,4,7,9,12,14,16,19,24][i]/12)),k,.045,(-.3,.3)[i%2]);put(st_,hit,k,.16)
CU,WP=1187/24,1187/24+48/24;put(st_,wh(1.6,260,3000),WP-.75,.16);put(st_,bell(880),WP,.06);put(st_,bell(1174.7),WP+.12,.04);put(st_,hit,WP,.26);put(st_,hit,CU,.10)
v=np.zeros((N,2))
for i,a in enumerate(S_['put']):put(v,np.load(f'l/{i}.npy'),a,.707)
from scipy.ndimage import uniform_filter1d;act=np.clip(uniform_filter1d((np.abs(v[:,0])>.012).astype(float),int(.25*SR))*2,0,1)[:,None]
m=mus/np.sqrt((mus**2).mean())*.075*(1-.55*act)+fx/np.sqrt((fx**2).mean())*.055*(1-.45*act)+st_*(1-.35*act)+v*1.15
dk=1-.62*np.clip((t-CU)/.12,0,1)*(1-np.clip((t-WP+.15)/.25,0,1));m*=dk[:,None];m*=(np.minimum(1,t/.15)*np.minimum(1,(T-t)/1.4))[:,None];m=np.tanh(m*1.1)*.9
w=wave.open('mix_l.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((m*32000).astype('<i2').tobytes());print(T,abs(m).max())
"""
s=s.replace("import numpy as np,wave;","import numpy as np,wave,json;S_=json.load(open('sched.json'));")
s=s.replace('def add(x,a,g,p):i=int(a*SR);x=x[:N-i]','def add(x,a,g,p):i=min(N,int(a*SR));x=x[:N-i]').replace('def put(b,x,a,g,p=0):i=int(a*SR)','def put(b,x,a,g,p=0):i=min(N,int(a*SR))')
exec(s)
