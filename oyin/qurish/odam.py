# MakeHuman'dan 6 xil odam: Mixamo skeletiga (Xbot/Soldier) moslab, bitta atlas bilan
import numpy as np,json,re,sys,struct
from PIL import Image
S='/tmp/claude-0/s/154332433481/scratchpad/';D=S+'deb/x/usr/share/makehuman/data/';G='/home/user/makehumancommunity/makehuman/makehuman/data/'
def npz(f):z=np.load(f);return z['coord'].astype(float),z['texco'],z['fvert'],z['fuvs'],z['group'],z
C0,T,F,FU,GR,z=npz(D+'3dobjs/base.npz');s=b''.join(z['fgstr']).decode();ix=list(z['fgidx'])+[len(s)];gn=[s[a:b] for a,b in zip(ix,ix[1:])];bg=np.array([gn[g]=='body' for g in GR])
sk=json.load(open(D+'rigs/default.mhskel'));wt=json.load(open(D+'rigs/default_weights.mhw'))['weights'];J=sk['joints'];BN=sk['bones']
B=[('Hips',None,'root'),('Spine','Hips','spine04'),('Spine1','Spine','spine03'),('Spine2','Spine1','spine02'),('Neck','Spine2','neck01'),('Head','Neck','head')]
for S_,q in(('Left','L'),('Right','R')):B+=[(S_+'Shoulder','Spine2','clavicle.'+q),(S_+'Arm',S_+'Shoulder','upperarm01.'+q),(S_+'ForeArm',S_+'Arm','lowerarm01.'+q),(S_+'Hand',S_+'ForeArm','wrist.'+q),(S_+'UpLeg','Hips','upperleg01.'+q),(S_+'Leg',S_+'UpLeg','lowerleg01.'+q),(S_+'Foot',S_+'Leg','foot.'+q),(S_+'ToeBase',S_+'Foot','toe1-1.'+q)]
N=[b[0] for b in B];par=[N.index(b[1]) if b[1] else -1 for b in B];src={b[2]:b[0] for b in B}
def mp(b):
    for a,c in(('spine05','Hips'),('spine01','Spine2'),('neck02','Neck'),('neck03','Neck')):
        if b==a:return c
    m=re.match(r'(shoulder01|upperarm02|lowerarm02|upperleg02|lowerleg02|pelvis|breast|metacarpal\d|finger.*|toe.*)\.([LR])',b)
    if m:
        S_={'L':'Left','R':'Right'}[m[2]];k=m[1];return {'shoulder01':S_+'Shoulder','upperarm02':S_+'Arm','lowerarm02':S_+'ForeArm','upperleg02':S_+'UpLeg','lowerleg02':S_+'Leg','pelvis':'Hips','breast':'Spine2'}.get(k,S_+'Hand' if k[0] in 'mf' else S_+'ToeBase')
    return src.get(b,'Head')
WM=np.zeros((len(C0),len(N)))
for b,l in wt.items():
    a=np.array(l)
    if len(a):np.add.at(WM,(a[:,0].astype(int),N.index(mp(b))),a[:,1])
WM[WM.sum(1)==0,N.index('Head')]=1;WM/=WM.sum(1,keepdims=True)
# --- animatsiyalar (Xbot)
b=open(S+'pop/w/Xbot.glb','rb').read();n=struct.unpack('<I',b[12:16])[0];gj=json.loads(b[20:20+n]);bn=b[28+n:]
def acc(i):
    a=gj['accessors'][i];v=gj['bufferViews'][a['bufferView']];k={'SCALAR':1,'VEC3':3,'VEC4':4,'MAT4':16}[a['type']];dt={5126:'<f4',5123:'<u2',5125:'<u4',5121:'u1'}[a['componentType']];o=v.get('byteOffset',0)+a.get('byteOffset',0);return np.frombuffer(bn,dt,a['count']*k,o).reshape(a['count'],k)
GN=gj['nodes'];pa={c:i for i,q in enumerate(GN) for c in q.get('children',[])};ni={q.get('name','').replace('mixamorig:',''):i for i,q in enumerate(GN)}
def qm(q):x,y,z,w=q;return np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
def mq(m):
    w=np.sqrt(max(0,1+m[0,0]+m[1,1]+m[2,2]))/2
    if w>1e-3:q=[(m[2,1]-m[1,2])/(4*w),(m[0,2]-m[2,0])/(4*w),(m[1,0]-m[0,1])/(4*w),w]
    else:
        i=np.argmax(np.diag(m));j,k=(i+1)%3,(i+2)%3;r=np.sqrt(max(1e-9,1+m[i,i]-m[j,j]-m[k,k]));q=[0,0,0,(m[k,j]-m[j,k])/(2*r)];q[i]=r/2;q[j]=(m[j,i]+m[i,j])/(2*r);q[k]=(m[k,i]+m[i,k])/(2*r)
    q=np.array(q);return q/np.linalg.norm(q)
def loc(i,rt={},tt={}):
    q=GN[i];M=np.eye(4)
    if 'matrix' in q:return np.array(q['matrix']).reshape(4,4).T
    M[:3,:3]=qm(rt.get(i,q.get('rotation',[0,0,0,1])))@np.diag(q.get('scale',[1,1,1]));M[:3,3]=tt.get(i,q.get('translation',[0,0,0]));return M
def glob(i,rt={},tt={}):return (glob(pa[i],rt,tt) if i in pa else np.eye(4))@loc(i,rt,tt)
sn=gj['skins'][0];IB=acc(sn['inverseBindMatrices']).reshape(-1,4,4).transpose(0,2,1);sj=sn['joints'];ms=next(i for i,q in enumerate(GN) if 'skin' in q);bind={}
arm=glob(pa[ni['Hips']])
for k in N:bind[k]=arm@np.linalg.inv(IB[sj.index(ni[k])]) if 0 else np.linalg.inv(IB[sj.index(ni[k])])
nr=lambda m:m/np.linalg.norm(m,axis=0)
Bp={k:bind[k][:3,3] for k in N};up=Bp['Head']-Bp['Hips'];print('bind up',up,'chap qo\'l',Bp['LeftHand']-Bp['LeftArm'],'oyoq',Bp['LeftToeBase']-Bp['LeftFoot'])
fr=np.eye(3)
if abs(up[2])>abs(up[1]):fr=np.array([[1,0,0],[0,0,1],[0,-1,0]]) if up[2]>0 else np.array([[1,0,0],[0,0,-1],[0,1,0]])
Rb={k:fr@nr(bind[k][:3,:3]) for k in N};Bp={k:fr@v for k,v in Bp.items()}
AN={};hipH=Bp['Hips'][1]-min(Bp['LeftToeBase'][1],Bp['RightToeBase'][1])
for a in gj['animations']:
    if a['name'] not in('idle','walk','run'):continue
    ch=[(c['target']['node'],c['target']['path'],a['samplers'][c['sampler']]) for c in a['channels']];tm=max((acc(q['input'])[:,0] for _,_,q in ch),key=len);dur=float(tm[-1]);nf=int(round(dur*(20 if a['name']!='idle' else 8)))+1;tt_=np.linspace(0,dur,nf);R=np.zeros((nf,len(N),4));H=[]
    dat=[(i,p,acc(q['input'])[:,0],acc(q['output'])) for i,p,q in ch]
    for f,t in enumerate(tt_):
        rt={};tr={}
        for i,p,x,y in dat:
            if p=='scale':continue
            k=np.clip(np.searchsorted(x,t),1,max(1,len(x)-1)) if len(x)>1 else 0
            if len(x)>1:
                u=np.clip((t-x[k-1])/(x[k]-x[k-1]+1e-9),0,1);A,B_=y[k-1],y[k];B_=-B_ if p=='rotation' and A@B_<0 else B_;v=A*(1-u)+B_*u
            else:v=y[0]
            if p=='rotation':rt[i]=v/np.linalg.norm(v)
            else:tr[i]=v
        Gm=[nr(glob(ni[k],rt,tr)[:3,:3]) for k in N]
        if f==0 and a['name']=='idle':print('idle bosh yuq',(glob(ni['Head'],rt,tr)[:3,3]-glob(ni['Hips'],rt,tr)[:3,3]).round(3))
        for j,k in enumerate(N):m=Gm[par[j]].T@Gm[j] if par[j]>=0 else Gm[j];q=mq(m);R[f,j]=q if f==0 or q@R[f-1,j]>=0 else -q
        H.append(glob(ni['Hips'],rt,tr)[:3,3])
    H=np.array(H);h0=H[:,1].mean();H=(H-[H[:,0].mean(),0,H[:,2].mean()]);H[:,2]-=np.linspace(H[0,2],H[-1,2],nf)*(abs(H[-1,2]-H[0,2])>.2)
    AN[a['name']]=dict(d=round(dur,3),n=nf,q=(R*32767).round().astype(int).ravel().tolist(),h=(H/h0).round(4).ravel().tolist());print(a['name'],dur,nf,h0)
json.dump(dict(bones=[[k,p] for k,p in zip(N,par)],an=AN),open('../web/harakat.json','w'),separators=(',',':'))
def rotab(a,b):
    a=a/np.linalg.norm(a);b=b/np.linalg.norm(b);v=np.cross(a,b);c=a@b;K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]);return np.eye(3)+K+K@K/(1+c)
def build(nm,sx,eth,wgt,cl,shoe,hair,skin,ht):
    C=C0.copy()
    def tgt(p,w):
        if w<=0:return
        for l in open(G+'targets/'+p+'.target'):
            if l[0] in '#\n':continue
            a=l.split();C[int(a[0])]+=np.array([float(v) for v in a[1:4]])*w
    for e,w in eth.items():tgt(f'macrodetails/{e}-{sx}-young',w)
    for k,w in(('averageweight',1-wgt),('maxweight',wgt)):tgt(f'macrodetails/universal-{sx}-young-averagemuscle-{k}',w)
    hd=lambda b:C[J[BN[b]['head']]].mean(0);P0=C;bv=np.unique(F[bg]);y0=C[bv][:,1].min();SC=ht/(C[bv][:,1].max()-y0);fin=lambda p:(p-np.array([0,y0,0]))*SC
    jp=np.array([fin(hd(b[2])) for b in B]);dels=set()
    def cloth(f,hide=True):
        c,t,q,fu,_,_=npz(D+f+'.npz');sc=[1,1,1];R=[];md=0
        for l in open(D+f+'.mhclo'):
            a=l.split()
            if not a or a[0][0]=='#':continue
            if a[0] in('x_scale','y_scale','z_scale'):i='xyz'.index(a[0][0]);sc[i]=abs(P0[int(a[1]),i]-P0[int(a[2]),i])/float(a[3])
            elif a[0]=='verts':md=1
            elif a[0]=='delete_verts':md=2
            elif md==1 and re.match(r'^\d',a[0]):R.append([float(v) for v in a] if len(a)>=9 else [float(a[0])]*3+[1,0,0,0,0,0])
            elif md==2 and hide and re.match(r'^\d',a[0]):
                i=0
                while i<len(a):
                    if i+2<len(a) and a[i+1]=='-':dels.update(range(int(a[i]),int(a[i+2])+1));i+=3
                    else:dels.add(int(a[i]));i+=1
        R=np.array(R);v=R[:,:3].astype(int);w=R[:,3:6];P=sum(P0[v[:,k]]*w[:,k:k+1] for k in range(3))+R[:,6:9]*np.array(sc);W=sum(WM[v[:,k]]*w[:,k:k+1] for k in range(3)).clip(0);W/=W.sum(1,keepdims=True);return fin(P),W,q,t,fu
    parts=[(cloth(f'clothes/{cl}/{cl}'),0),(cloth(f'clothes/{shoe}/{shoe}'),1)]
    if hair:parts.append((cloth(f'hair/{hair}/{hair}',False),3))
    bm=bg&~np.array([all(int(i) in dels for i in f) for f in F]);parts.append(((fin(C),WM,F[bm],T,FU[bm]),2));parts.append((cloth('eyes/low-poly/low-poly',False),4))
    # A-poza -> T-poza: har suyakni Mixamo yo'nalishiga buramiz
    ch={'LeftShoulder':'LeftArm','LeftArm':'LeftForeArm','LeftForeArm':'LeftHand','LeftUpLeg':'LeftLeg','LeftLeg':'LeftFoot','LeftFoot':'LeftToeBase'};ch.update({k.replace('Left','Right'):v.replace('Left','Right') for k,v in ch.items()})
    ch.update({'LeftHand':None,'RightHand':None});Rg=[np.eye(3)]*len(N);np_=jp.copy()
    for j,k in enumerate(N):
        if par[j]>=0:np_[j]=np_[par[j]]+Rg[par[j]]@(jp[j]-jp[par[j]]);Rg[j]=Rg[par[j]]
        c=ch.get(k)
        if c:
            i=N.index(c);d=Rg[j]@(jp[i]-jp[j]);Rg[j]=rotab(d,Bp[c]-Bp[k])@Rg[j]
    Rg=np.array(Rg);atl=Image.new('RGBA',(1024,1024),(60,45,40,255));
    def pic(f,sz,pos):im=Image.open(f).convert('RGBA').resize(sz,Image.LANCZOS);atl.paste(im,pos);return im
    rc=[(0,0,640,1024),(640,0,384,256),(640,256,384,384),(640,640,384,320),(640,960,64,64)]
    import glob as gb
    fs=[f'clothes/{cl}/{cl}_diffuse.png',gb.glob(D+f'clothes/{shoe}/*diffuse.png')[0],skin,gb.glob(D+f'hair/{hair}/*diffuse.png')[0] if hair else None,'eyes/materials/brown_eye.png']
    for f,r in zip(fs,rc):
        if f:pic(f if f[0]=='/' else D+f,r[2:],r[:2])
    ao=gb.glob(D+f'clothes/{cl}/*ao.png')
    if ao:
        a=np.array(atl).astype(float);o=np.array(Image.open(ao[0]).convert('L').resize((640,1024))).astype(float)/255;a[:,:640,:3]*=(.35+.65*o)[...,None];atl=Image.fromarray(a.astype('u1'))
    VP=[];VN=[];VU=[];VJ=[];VW=[];IX=[];off=0;tt=[]
    for (P,W,Q,uv,Qu),sl in parts:
        X=np.einsum('vb,bvi->vi',W,np.einsum('bij,bvj->bvi',Rg,P[None]-jp[:,None])+np_[:,None])
        nn=np.zeros_like(X)
        for i,j,k in((0,1,2),(0,2,3)):
            c=np.cross(X[Q[:,j]]-X[Q[:,i]],X[Q[:,k]]-X[Q[:,i]])
            for v in(i,j,k):np.add.at(nn,Q[:,v],c)
        nn/=np.maximum(np.linalg.norm(nn,axis=1,keepdims=True),1e-9)
        u,inv=np.unique(np.stack([Q.ravel(),Qu.ravel()],1),axis=0,return_inverse=True);inv=inv.reshape(-1,4);tri=np.concatenate([inv[:,[0,1,2]],inv[:,[0,2,3]]]);tri=tri[(tri[:,0]!=tri[:,1])&(tri[:,1]!=tri[:,2])&(tri[:,0]!=tri[:,2])]
        r=rc[sl];q=uv[u[:,1]]%1.0000001;VP.append(X[u[:,0]]);VN.append(nn[u[:,0]]);VU.append(np.c_[(r[0]+1+q[:,0]*(r[2]-2))/1024,(r[1]+1+(1-q[:,1])*(r[3]-2))/1024]);w=W[u[:,0]];o=np.argsort(-w,1)[:,:4];ww=np.take_along_axis(w,o,1);VJ.append(o);VW.append(ww/ww.sum(1,keepdims=True));IX.append(tri+off);off+=len(u);tt.append(len(tri))
    np.savez(f'o/odam_{nm}.npz',p=np.concatenate(VP).astype('f4'),n=np.concatenate(VN).astype('f4'),u=np.concatenate(VU).astype('f4'),j=np.concatenate(VJ).astype('u1'),w=np.concatenate(VW).astype('f4'),i=np.concatenate(IX).astype('u4'),jp=np_.astype('f4'),rb=np.array([mq(Rb[k]) for k in N]).astype('f4'));atl.save(f'o/odam_{nm}.png');print(nm,off,tt,'min y',np.concatenate(VP)[:,1].min().round(3))
sk_=D+'skins/textures/'
M_={'caucasian':.55,'asian':.45};me='middleage_lightskinned_male_diffuse.png'
import os;fl=[f for f in sorted(os.listdir(sk_)) if 'female' in f and 'light' in f];print(fl[:4])
build('a','male',M_,.35,'male_casualsuit05','shoes02','short04',sk_+me,1.80)
build('b','male',M_,.5,'male_casualsuit02','shoes01','short02',sk_+me,1.76)
build('c','male',M_,.6,'male_elegantsuit01','shoes03','short01',sk_+me,1.74)
build('d','female',M_,.3,'female_casualsuit01','shoes04','long01',sk_+fl[0],1.66)
build('e','female',M_,.3,'female_elegantsuit01','shoes05','ponytail01',sk_+fl[0],1.64)
build('m','male',M_,.5,'male_worksuit01','shoes02','short03',sk_+me,1.78)
