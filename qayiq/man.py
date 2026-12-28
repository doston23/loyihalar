import numpy as np,json,re,sys
from PIL import Image
D='../deb/x/usr/share/makehuman/data/';G='/home/user/makehumancommunity/makehuman/makehuman/data/'
def npz(f):z=np.load(f);return z['coord'].astype(float),z['texco'],z['fvert'],z['fuvs'],z['group'],z
C,T,F,FU,GR,z=npz(D+'3dobjs/base.npz');s=b''.join(z['fgstr']).decode();ix=list(z['fgidx'])+[len(s)];gn=[s[a:b] for a,b in zip(ix,ix[1:])]
def tgt(p,w):
    if w==0:return
    for l in open(G+'targets/'+p+'.target'):
        if l[0] in '#\n':continue
        a=l.split();C[int(a[0])]+=np.array([float(v) for v in a[1:4]])*w
for e,w in(('caucasian',.62),('asian',.38)):tgt(f'macrodetails/{e}-male-young',w)
for m,a in(('averagemuscle',.20),('maxmuscle',.80)):
    for k,b in(('averageweight',.25),('maxweight',.75)):
        tgt(f'macrodetails/universal-male-young-{m}-{k}',a*b);tgt(f'macrodetails/proportions/male-young-{m}-{k}-idealproportions',a*b*.45);tgt(f'macrodetails/height/male-young-{m}-{k}-maxheight',a*b*.12)
sk=json.load(open(D+'rigs/default.mhskel'));wt=json.load(open(D+'rigs/default_weights.mhw'))['weights'];J=sk['joints'];BN=sk['bones']
hd=lambda b:C[J[BN[b]['head']]].mean(0);tl=lambda b:C[J[BN[b]['tail']]].mean(0)
B=[('Hips',None,'root'),('Spine','Hips','spine04'),('Spine1','Spine','spine03'),('Spine2','Spine1','spine02'),('Neck','Spine2','neck01'),('Head','Neck','head')]
for S,q in(('Left','L'),('Right','R')):
    B+=[(S+'Shoulder','Spine2','clavicle.'+q),(S+'Arm',S+'Shoulder','upperarm01.'+q),(S+'ForeArm',S+'Arm','lowerarm01.'+q),(S+'Hand',S+'ForeArm','wrist.'+q),(S+'UpLeg','Hips','upperleg01.'+q),(S+'Leg',S+'UpLeg','lowerleg01.'+q),(S+'Foot',S+'Leg','foot.'+q),(S+'ToeBase',S+'Foot','toe1-1.'+q)]
    for i,f in enumerate(('Thumb','Index','Middle','Ring','Pinky')):
        for j in(1,2,3):B.append((f'{S}Hand{f}{j}',S+'Hand' if j==1 else f'{S}Hand{f}{j-1}',f'finger{i+1}-{j}.{q}'))
N=[b[0] for b in B];src={b[2]:b[0] for b in B}
def mp(b):
    for a,c in(('spine05','Hips'),('spine01','Spine2'),('neck02','Neck'),('neck03','Neck')):
        if b==a:return c
    m=re.match(r'(shoulder01|upperarm02|lowerarm02|upperleg02|lowerleg02|pelvis|breast|metacarpal\d|toe.*)\.([LR])',b)
    if m:
        S={'L':'Left','R':'Right'}[m[2]];k=m[1];return {'shoulder01':S+'Shoulder','upperarm02':S+'Arm','lowerarm02':S+'ForeArm','upperleg02':S+'UpLeg','lowerleg02':S+'Leg','pelvis':'Hips','breast':'Spine2'}.get(k,S+'Hand' if k[0]=='m' else S+'ToeBase')
    return src.get(b,'Head')
WM=np.zeros((len(C),len(N)))
for b,l in wt.items():
    a=np.array(l);
    if len(a):np.add.at(WM,(a[:,0].astype(int),N.index(mp(b))),a[:,1])
WM[WM.sum(1)==0,N.index('Head')]=1;WM/=WM.sum(1,keepdims=True)
body=F[[gn[g]=='body' for g in GR]];y0=C[np.unique(body)][:,1].min();ht=C[np.unique(body)][:,1].max()-y0;SC=1.80/ht;print('balandlik dm',ht)
P0=C.copy();fin=lambda p:(p-np.array([0,y0,0]))*SC
out={};blob=[];off=0
def put(name,a,dt):
    global off
    a=np.ascontiguousarray(a.astype(dt));b=a.tobytes();b+=b'\0'*(-len(b)%4);out[name]=[off,a.size,dt];blob.append(b);off+=len(b)
def normals(P,Q):
    n=np.zeros_like(P)
    for i,j,k in((0,1,2),(0,2,3)):
        c=np.cross(P[Q[:,j]]-P[Q[:,i]],P[Q[:,k]]-P[Q[:,i]]);
        for v in(i,j,k):np.add.at(n,Q[:,v],c)
    return n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9)
def emit(name,P,W,Q,uv,Qu,col=None):
    n=normals(P,Q);key=np.stack([Q.ravel(),Qu.ravel()],1);u,inv=np.unique(key,axis=0,return_inverse=True);inv=inv.reshape(-1,4)
    tri=np.concatenate([inv[:,[0,1,2]],inv[:,[0,2,3]]]);tri=tri[(tri[:,0]!=tri[:,1])&(tri[:,1]!=tri[:,2])&(tri[:,0]!=tri[:,2])]
    w=W[u[:,0]];o=np.argsort(-w,1)[:,:4];ww=np.take_along_axis(w,o,1);ww/=ww.sum(1,keepdims=True)
    put(name+'.position',P[u[:,0]],'<f4');put(name+'.normal',n[u[:,0]],'<f4');put(name+'.uv',uv[u[:,1]],'<f4');put(name+'.skinIndex',o,'<u2');put(name+'.skinWeight',ww,'<f4');put(name+'.index',tri,'<u4')
    if col is not None:put(name+'.color',col[u[:,0]],'<f4')
    print(name,len(u),len(tri))
dels=set()
def cloth(f,hide=True):
    c,t,q,fu,_,_=npz(D+f+'.npz');sc=[1,1,1];R=[];md=0
    for l in open(D+f+'.mhclo'):
        a=l.split()
        if not a or a[0][0]=='#':continue
        if a[0] in('x_scale','y_scale','z_scale'):sc['xyz'.index(a[0][0])]=abs(P0[int(a[1]),'xyz'.index(a[0][0])]-P0[int(a[2]),'xyz'.index(a[0][0])])/float(a[3])
        elif a[0]=='verts':md=1
        elif a[0]=='delete_verts':md=2
        elif md==1 and re.match(r'^\d',a[0]):R.append([float(v) for v in a] if len(a)>=9 else [float(a[0])]*3+[1,0,0,0,0,0])
        elif md==1:pass
        elif md==2 and hide:
            i=0
            while i<len(a):
                if i+2<len(a) and a[i+1]=='-':dels.update(range(int(a[i]),int(a[i+2])+1));i+=3
                else:dels.add(int(a[i]));i+=1
    R=np.array(R);v=R[:,:3].astype(int);w=R[:,3:6];P=sum(P0[v[:,k]]*w[:,k:k+1] for k in range(3))+R[:,6:9]*np.array(sc);W=sum(WM[v[:,k]]*w[:,k:k+1] for k in range(3)).clip(0);W/=W.sum(1,keepdims=True);assert len(P)==len(c)
    return fin(P),W,q,t,fu
suit=cloth('clothes/male_casualsuit05/male_casualsuit05');emit('suit',*suit)
emit('shoe',*cloth('clothes/shoes02/shoes02'));hair=cloth('hair/short04/short04',False);emit('hair',*hair);emit('brow',*cloth('eyebrows/eyebrow012/eyebrow012',False));emit('lash',*cloth('eyelashes/eyelashes01/eyelashes01',False));emit('eye',*cloth('eyes/low-poly/low-poly',False))
P=fin(C);bm=np.array([gn[g]=='body' for g in GR])&~np.array([all(int(i) in dels for i in f) for f in F])
# soqol niqobi: jag', iyak, mo'ylov
E_=fin(np.array([hd('eye.L')]))[0];hy=E_[1];x,y,zz=P.T;ss=lambda a,b,v:(lambda q:q*q*(3-2*q))(np.clip((v-a)/(b-a),0,1))
low=1-ss(hy-.072,hy-.045,y+.16*np.abs(x)*0-.35*np.maximum(0,.075-zz)*0);m=low*ss(hy-.122,hy-.106,y-.10*np.maximum(0,.115-zz));lips=np.exp(-((x/.026)**4+((y-(hy-.078))/.0085)**4));m*=(1-.9*lips);side=ss(.055,.066,np.abs(x))*ss(hy-.12,hy-.06,y)*(1-ss(hy-.03,hy+.0,y))*ss(.0,.02,zz)*(1-ss(.055,.075,zz));m=np.maximum(m,side*.6)
from scipy.spatial import cKDTree
hA=np.array(Image.open(D+'hair/short04/short04_diffuse.png').convert('RGBA'))[:,:,3]/255.;hp=[]
for a in np.linspace(.05,.95,7):
    for b in np.linspace(.05,.95,7):
        w_=np.array([(1-a)*(1-b),a*(1-b),a*b,(1-a)*b]);u_=(hair[3][hair[4]]*w_[None,:,None]).sum(1);k_=hA[np.clip(((1-u_[:,1])*hA.shape[0]).astype(int),0,hA.shape[0]-1),np.clip((u_[:,0]*hA.shape[1]).astype(int),0,hA.shape[1]-1)]>.75;hp.append((hair[0][hair[2]]*w_[None,:,None]).sum(1)[k_])
hd_=cKDTree(np.concatenate(hp)).query(P)[0];sc_=(1-ss(.004,.013,hd_))*(y>hy-.03);fr=ss(.040,.066,zz);jaw=ss(hy-.122+.40*np.maximum(0,.11-zz),hy-.108+.40*np.maximum(0,.11-zz),y);m=m*fr*jaw;col=np.stack([m*(np.abs(x)<.11)*(y>hy-.2),sc_,0*m],1);emit('body',P,WM,F[bm],T,FU[bm],col)
# jilet: tananing o'zidan qobiq
tg=np.array([gn[g]=='helper-tights' for g in GR]);Q=F[tg];sh=fin(np.array([hd('upperarm01.L')]))[0];hip=fin(np.array([hd('root')]))[0];nk=fin(np.array([hd('neck01')]))[0];print('yelka',sh,'chanoq',hip,'bo\'yin',nk,'ko\'z',E_)
cen=P[Q].mean(1);k=(cen[:,1]>hip[1]+.10)&(cen[:,1]<nk[1]+.005)&(np.abs(cen[:,0])<sh[0]-.030);Q=Q[k];ids,inv=np.unique(Q,return_inverse=True);Q=inv.reshape(-1,4);V=P[ids];W=WM[ids]
def sub(V,W,Q):
    ed={};nv=[*V];nw=[*W]
    def mid(a,b):
        k=(min(a,b),max(a,b))
        if k not in ed:ed[k]=len(nv);nv.append((V[a]+V[b])/2);nw.append((W[a]+W[b])/2)
        return ed[k]
    o=[]
    for a,b,c,d in Q:
        e,f,g,h=mid(a,b),mid(b,c),mid(c,d),mid(d,a);m=len(nv);nv.append((V[a]+V[b]+V[c]+V[d])/4);nw.append((W[a]+W[b]+W[c]+W[d])/4);o+=[(a,e,m,h),(e,b,f,m),(m,f,c,g),(h,m,g,d)]
    return np.array(nv),np.array(nw),np.array(o)
def relax(V,Q,it,al=.5):
    e=np.concatenate([Q[:,[i,(i+1)%4]] for i in range(4)]);u,c=np.unique(np.sort(e,1),axis=0,return_counts=True);bd=np.zeros(len(V),bool);bd[u[c==1].ravel()]=1
    for _ in range(it):
        s=np.zeros_like(V);n=np.zeros(len(V))
        for sel in(c>0,):
            a,b=u[sel].T;in_=~bd[a]|bd[b];np.add.at(s,a[in_],V[b[in_]]);np.add.at(n,a[in_],1);in_=~bd[b]|bd[a];np.add.at(s,b[in_],V[a[in_]]);np.add.at(n,b[in_],1)
        V=V*(1-al)+al*s/np.maximum(n,1)[:,None]
    return V,bd
V,b0=relax(V,Q,6)
e=np.concatenate([Q[:,[i,(i+1)%4]] for i in range(4)]);u,c_=np.unique(np.sort(e,1),axis=0,return_counts=True);be=u[c_==1]
for _ in range(25):
    s_=np.zeros_like(V);n_=np.zeros(len(V));np.add.at(s_,be[:,0],V[be[:,1]]);np.add.at(s_,be[:,1],V[be[:,0]]);np.add.at(n_,be.ravel(),1);k_=n_>0;V[k_]=.5*V[k_]+.5*s_[k_]/n_[k_][:,None]
V,_=relax(V,Q,4);n=normals(V,Q);V=V+n*.029
for _ in range(2):V,W,Q=sub(V,W,Q)
V,bd=relax(V,Q,8);n=normals(V,Q);n[:,1]*=.35;n/=np.linalg.norm(n,axis=1,keepdims=True)
from scipy.spatial import cKDTree
de=cKDTree(V[bd]).query(V)[0];ed=np.sqrt(ss(0,.035,de));yy=V[:,1];xx=V[:,0]
seg=np.abs(np.sin((yy-hip[1])*np.pi/.083))**.45;zip_=np.exp(-(xx/.012)**2)*(V[:,2]>.0);th=.008+.022*ed*(.55+.45*seg)*(1-.55*zip_)*(1-.35*ss(sh[1]-.02,sh[1]+.04,yy))
V=V+n*th[:,None];c=np.tile([.62,.095,.008],(len(V),1));c*=(.72+.28*seg)[:,None]
sy=lambda y_,w:np.abs(yy-y_)<w
for y_ in(hip[1]+.175,hip[1]+.335):
    q=sy(y_,.0165)&(ed>.3);c[q]=[.018,.018,.02];V[q]+=n[q]*.004
q=sy(sh[1]-.075,.017)&(ed>.3);c[q]=[.62,.63,.60];q=(np.abs(xx)<.008)&(V[:,2]>0);c[q]=[.02,.02,.022];c[bd|(de<.008)]=[.05,.04,.035]
V=np.array(V);sV,sQ=suit[0],suit[2];sN=normals(sV,sQ);cQ=sV[sQ];pts=np.concatenate([sV,cQ.mean(1),(cQ+cQ[:,[1,2,3,0]]).reshape(-1,3)/2]);qN=sN[sQ];nn=np.concatenate([sN,qN.mean(1),(qN+qN[:,[1,2,3,0]]).reshape(-1,3)/2]);
ar=suit[1][:,[i for i,q in enumerate(N) if 'Arm' in q or 'Hand' in q]].sum(1);aa=np.concatenate([ar,ar[sQ].mean(1),((ar[sQ]+ar[sQ[:,[1,2,3,0]]])/2).ravel()]);ok=(aa<.35)&(pts[:,1]<nk[1]-.03);pts=pts[ok];nn=nn[ok];kd=cKDTree(pts)
for it in range(4):
    dd,i_=kd.query(V,k=3);sd=((V[:,None]-pts[i_])*nn[i_]).sum(2);df=np.maximum(0,.010-np.where(dd<.05,sd,9).min(1))*1.0;print('ichida',(df>.002).sum());V=V+n*np.minimum(df,.02)[:,None]
    if it<3:
        U,_=relax(V,Q,1,.35);V=np.where((df>.001)[:,None],U,V)
e=np.concatenate([Q[:,[i,(i+1)%4]] for i in range(4)]);u,c_=np.unique(np.sort(e,1),axis=0,return_counts=True);be=u[c_==1]
for it in range(40):
    s_=np.zeros_like(V);n_=np.zeros(len(V));np.add.at(s_,be[:,0],V[be[:,1]]);np.add.at(s_,be[:,1],V[be[:,0]]);np.add.at(n_,be.ravel(),1);k_=n_>0;V[k_]=.5*V[k_]+.5*s_[k_]/n_[k_][:,None]
    if it%4==0:
        U,_=relax(V,Q,1,.6);V=np.where((de<.03)[:,None]&~k_[:,None],U,V)
W=np.array(W);W[:,[i for i,q in enumerate(N) if 'Arm' in q or 'Hand' in q]]*=.15;W/=W.sum(1,keepdims=True)
emit('vest',V,W,Q,np.zeros((len(V),2))+V[:,:2]*6,Q,c)
JP=[fin(np.array([hd(b[2])]))[0].tolist() for b in B]
json.dump(dict(parts=out,bones=[[b[0],N.index(b[1]) if b[1] else -1] for b in B],joints=JP),open('odam/man.json','w'));open('odam/man.bin','wb').write(b''.join(blob))
def tx(a,b,sz=None,mode=None):
    im=Image.open(D+a);im=im.convert(mode) if mode else im
    if sz and max(im.size)>sz:im=im.resize((sz,sz),Image.LANCZOS)
    im.save('odam/'+b,**({'quality':93} if b.endswith('jpg') else {}))
tx('skins/textures/middleage_lightskinned_male_diffuse.png','skin.jpg',4096,'RGB')
for k in('diffuse','normal','ao'):tx(f'clothes/male_casualsuit05/male_casualsuit05_{k}.png',f'suit_{k}.jpg',2048,'RGB')
tx('clothes/shoes02/shoes02_diffuse.png','shoe.jpg',1024,'RGB');tx('hair/short04/short04_diffuse.png','hair.png',2048,'RGBA');tx('eyebrows/eyebrow012/eyebrow012.png','brow.png',None,'RGBA');tx('eyelashes/eyelashes01/eyelashes01.png','lash.png',None,'RGBA');tx('eyes/materials/brown_eye.png','eye.png',None,'RGBA')
q=P[np.unique(F[[gn[g]=='body' for g in GR]])]
print('EYE',E_)
for h in(-.02,-.01,0,.01,.015):
    b=q[np.abs(q[:,1]-hy-h)<.006];print(h,'burun',b[np.abs(b[:,0])<.004][:,2].max(),'kengl',[round(float(np.abs(b[(np.abs(b[:,2]-z)<.01)][:,0]).max()),4) if (np.abs(b[:,2]-z)<.01).any() else None for z in(.0,.02,.04,.06,.08,.1,.12)],'old',[round(float(b[np.abs(np.abs(b[:,0])-x)<.007][:,2].max()),4) for x in(.015,.03,.045,.06)])
