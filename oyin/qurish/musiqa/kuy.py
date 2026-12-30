# Har bir mashina uchun alohida original kuy: hammasi shu yerda hisoblab yaratiladi, tayyor yozuv yoki namuna olinmagan
import numpy as np,sys,subprocess,os
from scipy.signal import lfilter,butter,sosfilt,fftconvolve
SR=44100;rng=np.random.default_rng(7);TAU=2*np.pi
def T(d):return np.arange(int(d*SR))/SR
def bf(x,k,f,o=2):return sosfilt(butter(o,np.array(f)/(SR/2),k,output='sos'),x)
nz=lambda n:rng.standard_normal(n)
C={}
def memo(f):
    def g(*a):
        k=(f.__name__,)+a
        if k not in C:C[k]=f(*a)
        return C[k]
    return g
@memo
def torli(m,d,br):                       # dutor / rubob: Karplus-Strong
    f=440*2**((m-69)/12);out=0
    for c in(1.,1.0035):
        N=int(SR/(f*c)-.5);fr=SR/(f*c)-.5-N;n=int(d*SR);x=np.zeros(n);b=nz(N);b=bf(b,'lowpass',min(9000,900+br*7000),1);p=int(N*.17)+1;b=b-np.roll(b,p);x[:N]=b[:n]
        g=.996 if m<60 else .993;a=np.zeros(N+3);a[0]=1;a[N]-=g*.5*(1-fr);a[N+1]-=g*.5;a[N+2]-=g*.5*fr;out=out+lfilter([1],a,x)
    out=bf(out,'highpass',90);t=T(d);body=out+.7*bf(out,'bandpass',[320,760]);return body/np.abs(body).max()*np.minimum(1,(d-t)/.03)
@memo
def nay(m,d):
    t=T(d);f=440*2**((m-69)/12);v=1+.008*np.sin(TAU*5.4*t)*np.minimum(1,t/.35)-.03*np.exp(-t/.035);p=TAU*np.cumsum(f*v)/SR;a=np.minimum(1,t/.06)*np.minimum(1,(d-t)/.08);x=np.sin(p)+.32*np.sin(2*p)+.16*np.sin(3*p)+.05*np.sin(4*p);x+=.10*bf(nz(len(t)),'bandpass',[f*.9,min(15000,f*3.2)]);return x*a*(.88+.12*np.sin(TAU*5.4*t))
@memo
def surnay(m,d):
    t=T(d);f=440*2**((m-69)/12);v=1+.010*np.sin(TAU*6*t)*np.minimum(1,t/.2)-.05*np.exp(-t/.03);p=np.cumsum(f*v)/SR;x=2*(p%1)-1;x=bf(x,'bandpass',[700,3600],1);return x/np.abs(x).max()*np.minimum(1,t/.02)*np.minimum(1,(d-t)/.05)
@memo
def karnay(m,d):
    t=T(d);f=440*2**((m-69)/12);p=np.cumsum(f*(1-.06*np.exp(-t/.05)))/SR;x=(2*(p%1)-1);e=np.minimum(1,t/.05);x=bf(x,'lowpass',1300)*e*np.minimum(1,(d-t)/.12);return np.tanh(2.2*x)
@memo
def sint(m,d,kes):
    t=T(d);f=440*2**((m-69)/12);x=sum(2*((f*c*t+q)%1)-1 for c,q in((1,.1),(1.007,.4),(.993,.7)));x=bf(x,'lowpass',kes);return x/3*np.minimum(1,t/.006)*np.exp(-t*2.2)*np.minimum(1,(d-t)/.03)
@memo
def akk(ms,d):
    t=T(d);x=0
    for m in ms:
        f=440*2**((m-69)/12)
        for c in(.996,1,1.0045):x=x+2*((f*c*t+rng.random())%1)-1
    return bf(x,'lowpass',1500)/len(ms)/3*np.minimum(1,t/.25)*np.minimum(1,(d-t)/.25)
@memo
def garmon(ms,d):                        # akkordeon
    t=T(d);x=0
    for m in ms:
        f=440*2**((m-69)/12)
        for c in(1,1.006):x=x+np.sign(np.sin(TAU*f*c*t+rng.random()*6))*.6+np.sin(TAU*f*c*t)
    return bf(x,'lowpass',3200)/len(ms)/3*np.minimum(1,t/.02)*np.minimum(1,(d-t)/.04)
@memo
def bas(m,d,tur):
    t=T(d);f=440*2**((m-69)/12)
    if tur=='808':return np.tanh(1.8*np.sin(TAU*np.cumsum(f*(1+1.2*np.exp(-t/.018)))/SR))*np.exp(-t*1.5)*np.minimum(1,(d-t)/.03)
    x=bf(2*((f*t)%1)-1,'lowpass',520 if tur=='yum' else 1100);return np.tanh(1.7*x+.8*np.sin(TAU*f*t))*np.minimum(1,t/.005)*np.exp(-t*2)*np.minimum(1,(d-t)/.02)
@memo
def zarb(k):
    if k=='D':t=T(.42);return np.sin(TAU*np.cumsum(78+74*np.exp(-t/.03))/SR)*np.exp(-t*11)+.25*bf(nz(len(t)),'lowpass',900)*np.exp(-t*60)+.10*jr(t,9)
    if k=='T':t=T(.2);return .7*bf(nz(len(t)),'bandpass',[1300,4200])*np.exp(-t*38)+.35*np.sin(TAU*410*t)*np.exp(-t*34)+.18*jr(t,16)
    if k=='t':return zarb('T')*.42
    if k=='K':t=T(.36);return np.tanh(2*np.sin(TAU*np.cumsum(48+130*np.exp(-t/.022))/SR)*np.exp(-t*9))+.2*nz(len(t))*np.exp(-t*300)
    if k=='S':t=T(.24);return .8*bf(nz(len(t)),'bandpass',[900,7500])*np.exp(-t*20)+.4*np.sin(TAU*190*t)*np.exp(-t*26)
    if k=='C':t=T(.22);e=sum(np.exp(-np.maximum(0,t-o)*70)*(t>=o) for o in(0,.011,.024));return .6*bf(nz(len(t)),'bandpass',[1000,3800])*e
    if k=='h':t=T(.06);return .34*bf(nz(len(t)),'highpass',7500)*np.exp(-t*75)
    if k=='H':t=T(.26);return .30*bf(nz(len(t)),'highpass',7000)*np.exp(-t*14)
def jr(t,q):return bf(nz(len(t)),'bandpass',[5200,9800])*np.exp(-t*q)
MOD={'hij':[0,1,4,5,7,8,10],'min':[0,2,3,5,7,8,10],'har':[0,2,3,5,7,8,11],'maj':[0,2,4,5,7,9,11],'fri':[0,1,3,5,7,8,10],'dor':[0,2,3,5,7,9,10]}
def nota(mod,r,g):o,i=divmod(g,7);return r+12*o+MOD[mod][i]
class Kuy:
    def __init__(s,bpm,q,takt):s.st=60/bpm/q;s.ps=q;s.takt=takt;s.n=int(round(takt*16*s.st*SR));s.L=np.zeros((2,s.n+0));s.R=np.zeros((2,s.n))
    def q(s,x,i,v,pan=0,rev=.12):                          # i - qadam raqami; dumi boshiga o'raladi
        p=int(i*s.st*SR)%s.n;l=len(x);k=0
        while k<l:
            m=min(l-k,s.n-p)
            for c,g in((0,np.cos((pan+1)*np.pi/4)),(1,np.sin((pan+1)*np.pi/4))):s.L[c,p:p+m]+=x[k:k+m]*v*g;s.R[c,p:p+m]+=x[k:k+m]*v*g*rev
            k+=m;p=0
    def usul(s,pat,v,b0,b1,pan=0,swing=0):
        n=s.takt
        for b in range(b0,b1):
            for i,k in enumerate(pat[b%len(pat)] if isinstance(pat,list) else pat):
                if k!='.':s.q(zarb(k),b*n+i+(swing if i%2 else 0),v*(.88+.24*rng.random()),pan+(.18 if k in 'Tt' else 0),.10)
    def tugat(s,nm,yum=0):
        ir=np.zeros((2,int(1.7*SR)));t=T(1.7)
        for c in(0,1):ir[c]=bf(nz(len(t)),'bandpass',[250,5200])*np.exp(-t*3.6);ir[c]/=np.sqrt((ir[c]**2).sum())
        o=[]
        for c in(0,1):
            w=fftconvolve(np.concatenate([s.R[c],s.R[c]]),ir[c])[s.n:2*s.n];o.append(s.L[c]+.9*w)
        x=np.array(o);x=bf(x,'highpass',32);x/=np.sqrt((x**2).mean());x=np.tanh(x*.42)/np.tanh(1.6)
        if yum:x=bf(x,'lowpass',yum,1)
        x=x/np.abs(x).max()*.89;y=np.concatenate([x,x[:,:int(.3*SR)]],1);pcm=(y.T*32767).astype('<i2').tobytes()
        subprocess.run(['ffmpeg','-y','-loglevel','error','-f','s16le','-ar',str(SR),'-ac','2','-i','-','-b:a','80k','-metadata','title='+nm,nm+'.mp3'],input=pcm,check=True)
        rms=20*np.log10(np.sqrt((x**2).mean()));print(nm,round(s.n/SR,3),'s',os.path.getsize(nm+'.mp3')//1024,'KB rms',round(rms,1),'cho‘qqi',round(np.abs(x).max(),2));return s.n/SR
def oh(s,mod,r,sat,f,b0,v,pan=0,rev=.2,oct=0,d=1.):
    """sat - taktlar ro'yxati, har taktda (qadam,daraja,uzunlik)"""
    for b,tk in enumerate(sat):
        for i,g,l in tk:s.q(f(nota(mod,r,g)+oct,max(.12,l*s.st*d)),(b0+b)*s.takt+i,v*(1.12 if i==0 else .92+.1*rng.random()),pan,rev)
def P(t):                                 # "0:4:2 2:5:2 ..." -> qadam:daraja:uzunlik ; taktlar '|'
    return[[tuple(map(int,q.split(':')))for q in b.split()]for b in t.split('|')]
