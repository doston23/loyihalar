# Mashina modelini o'yinga tayyorlash: yo'nalish, o'lcham, material turlari, g'ildirak ajratish, AO, raqam belgisi
# turlar: 0 plastik 1 bo'yoq 2 oyna 3 fara 4 orqa chiroq 5 xrom/disk 6 sariq 7 shina 8 salon 9 yaltiroq qora 10 rasmli kuzov 11 rasmli detal 12 raqam
import bpy,sys,json,numpy as np,math
from mathutils import Vector
from mathutils.bvhtree import BVHTree
C={
'damas':dict(s='damas3',f='-x',L=3.485,H=1.92,t={0:0,1:5,2:8,3:'w',4:4,5:1,6:0,7:0,8:4,9:1,10:8,11:2,12:8,13:0,14:5,15:6},tire=[0,7],r=.27),
'nexia':dict(s='nexia',f='-y',L=4.48,H=1.40,t={0:10,1:'g',2:11},tire=[2],tex={0:'Image_3',1:'Image_0',2:'Image_6'}),
'malibu':dict(s='malibu',f='-y',L=4.93,H=1.455,t={0:9,1:5,2:5,3:2,4:8,5:6,6:1,7:4,8:7,9:3,10:4,11:5},tire=[8]),
'gentra':dict(s='aveo09',f='-y',L=4.515,H=1.445,W=.955,t={0:1,1:5,2:2,3:11,4:'a',5:5,6:7},tire=[6],tex={3:'Image_0',4:'Image_0'}),
'cobalt':dict(s='cruze',f='-y',L=4.479,H=1.50,W=.985,t={0:1,1:9,2:0,3:'q',4:None,5:8,6:0,7:0,8:5,9:5,10:0,11:5,12:None,13:5,14:0,15:'l',16:6,17:3,18:None,19:9,20:7,21:8,22:2,23:0,24:0,25:4,26:5,27:5,28:4,29:4},tire=[20]),
'spark':dict(s='aveo12',f='-x',L=3.64,H=1.52,W=.96,t={0:0,1:8,2:1,3:5,4:2,5:'l',6:5,7:'t',8:6,9:None,10:4,11:3,12:5},tire=[7]),
'matiz':dict(s='c1',f='-x',L=3.495,H=1.485,W=.93,zmax=.905,t={0:1,1:0,2:5,3:2,4:2,5:'h',6:4,7:0,8:0,9:4,10:5,11:7},tire=[11]),
'jiguli':dict(s='vaz',f='-y',L=4.145,H=1.446,t={0:11,1:10,2:11,3:'l',4:8,5:2},tire=[0],tex={0:'Image_2',1:'Image_12',2:'Image_8',4:'Image_0'}),
}
nm=sys.argv[-1];c=C[nm];z=np.load(f"x/{c['s']}.npz");I=json.load(open(f"x/{c['s']}.json"));P,N,U,K=(z[k].astype('f8') if k!='K' else z[k] for k in'PNUK')
if c.get('zmax'):
    lo,hi=P[...,2].min(),P[...,2].max();k=P[...,2].max(1)<lo+(hi-lo)*c['zmax'];P,N,U,K=P[k],N[k],U[k],K[k]
R=np.array([[1,0,0],[0,0,1],[0,-1,0]]) if c['f']=='-y' else np.array([[0,-1,0],[0,0,1],[-1,0,0]]);P=P@R.T;N=N@R.T
q=P.reshape(-1,3);lo,hi=q.min(0),q.max(0);s=c['L']/(hi[2]-lo[2]);sy=c['H']/(hi[1]-lo[1]);S=np.array([s*c.get('W',1),sy,s]);P=(P-[(lo[0]+hi[0])/2,lo[1],(lo[2]+hi[2])/2])*S;N=N/S;N/=np.maximum(np.linalg.norm(N,axis=2,keepdims=True),1e-9)
fn=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]);ar=np.linalg.norm(fn,axis=1)/2;fn/=np.maximum(ar[:,None]*2,1e-12);g=ar>1e-9;P,N,U,K,fn,ar=P[g],N[g],U[g],K[g],fn[g],ar[g]
bad=np.linalg.norm(N,axis=2)<.5;N[bad]=np.repeat(fn[:,None],3,1)[bad]
# --- g'ildiraklar: yerga tegish nuqtasi -> aylana
wt=np.isin(K,c['tire']);WC=[];cen=P.mean(1);ph=s/sy;isw=np.zeros(len(P),int)
for i,(sx,sz) in enumerate(((1,1),(-1,1),(1,-1),(-1,-1))):
    m=wt&(cen[:,0]*sx>.3)&(cen[:,2]*sz>.5);v=P[m].reshape(-1,3);b=v[v[:,1]<.03];z0=np.median(b[:,2]);best=(0,)
    for r in np.arange(.22,.40,.004):
        for dz in np.arange(-.06,.061,.01):
            d=np.hypot((v[:,1]*ph-r),v[:,2]-z0-dz);k=np.abs(d-r)<.006
            a=np.unique((np.arctan2(v[k,1]*ph-r,v[k,2]-z0-dz)*8).astype(int)).size+min(k.sum(),2000)/4000
            if a>best[0]:best=(a,r,z0+dz)
    a,r,zc=best;d=np.hypot(P[...,1]*ph-r,P[...,2]-zc);xs=v[(np.abs(np.hypot(v[:,1]*ph-r,v[:,2]-zc)-r)<.012)][:,0];x0,x1=np.percentile(xs,1),np.percentile(xs,99)
    ins=(d.max(1)<r*1.03)&(cen[:,0]*sx>min(abs(x0),abs(x1))-.02)&(cen[:,0]*sx<max(abs(x0),abs(x1))+.045);T=[c['t'].get(k) for k in range(len(I))];pm=np.array([t in(1,) for t in T])[K];ins&=~pm;isw[ins]=i+1;WC.append((x0,x1,r,zc,int(ins.sum())))
print(nm,'gildirak',[(round(a,2),round(b,2),round(r,3),round(zz,2),n) for a,b,r,zz,n in WC])
r0=np.median([w[2] for w in WC]);xa=max((w[0]+w[1])/2 for w in WC);g=[((1 if i%2==0 else -1)*xa,(WC[i//2*2][3]+WC[i//2*2+1][3])/2) for i in range(4)]
# --- material turlari
lin=lambda v:np.where(v<=.04045,v/12.92,((v+.055)/1.055)**2.4);col=np.zeros((len(P),3));tag=np.full(len(P),-1);tx=np.full(len(P),-1);TX=[]
for i,d in enumerate(I):
    t=c['t'].get(i,0);k=K==i
    if t is None or not k.any():continue
    b=np.array(d.get('c',[.5]*4)[:3]);fr=cen[:,2]>0;col[k]=b;hy=cen[:,1]
    if t=='h':tag[k&fr]=3;tag[k&~fr]=5;col[k&~fr]=.6
    elif t=='l':tag[k&fr]=3;tag[k&~fr]=4 if nm=='jiguli' else 5;col[k&~fr]=.5
    elif t=='w':tag[k]=5;col[k]=.7
    elif t=='t':tag[k]=np.where(isw[k]>0,7,0)
    elif t=='g':L=(hy<.92)&(np.abs(cen[:,2])>c['L']*.34);tag[k&~L]=2;tag[k&L&fr]=3;tag[k&L&~fr]=11
    elif t=='a':tag[k]=11
    elif t=='q':tag[k]=0;col[k]=.015
    else:tag[k]=t
    if i in c.get('tex',{}) :
        n=c['tex'][i];TX.append(n) if n not in TX else 0;w=k&np.isin(tag,[8,10,11]);tx[w]=TX.index(n);col[w]=1
k=tag>=0;P,N,U,K,fn,ar,col,tag,tx,isw,cen=[a[k] for a in(P,N,U,K,fn,ar,col,tag,tx,isw,cen)]
if nm=='damas':tag[(isw>0)&(K==0)]=7;tag[(isw>0)&(K==7)]=5
if nm=='matiz':# begona belgini olib tashlash
    k=(tag==5)&(np.abs(cen[:,0])<.2)&(np.abs(cen[:,2])>1.35)&(cen[:,1]>.5);print('  belgi',k.sum());tag[k]=99
col[tag==2]=[.012,.016,.018];w=(isw>0)&(tag==5);col[w]=np.maximum(col[w],.42);col[tag==7]=np.clip(col[tag==7],.012,.03);col[(tag==5)&(isw==0)]=np.maximum(col[(tag==5)&(isw==0)],.35);col[(tag==0)]=np.clip(col[tag==0],.012,.2)
k=tag!=99;P,N,U,K,fn,ar,col,tag,tx,isw,cen=[a[k] for a in(P,N,U,K,fn,ar,col,tag,tx,isw,cen)]
# --- atlas UV: 2x2 katak (1024), 4-chisi oq
uv=np.full(U.shape,.97)
for i in range(len(TX)):
    k=tx==i;u=U[k];u=u-np.floor(u.mean(1,keepdims=True));u=np.clip(u,.003,.997);uv[k]=(u*.5+[(i%2)*.5,(i//2)*.5]) if len(TX)>1 else u*.94
if len(TX)>=4:# interyer uchun: 4-katakning 90%i
    pass
# --- raqam: old va orqaga nur bilan joylash
bd=isw==0;bv=BVHTree.FromPolygons(P[bd].reshape(-1,3).tolist(),np.arange(bd.sum()*3).reshape(-1,3).tolist());pl=[]
for sg in(1,-1):
    bs=None
    for y in np.arange(.38,.95,.03):
        h=[bv.ray_cast(Vector((x,y+dy,sg*4)),Vector((0,0,-sg)))[0] for x in(-.22,0,.22) for dy in(-.045,.045)]
        if any(a is None for a in h):continue
        zz=np.array([a[2]*sg for a in h]);fl=np.ptp(zz)+(.0 if sg>0 else abs(y-.72)*.25)+(abs(y-.45)*.35 if sg>0 else 0)-zz.max()*.3
        if bs is None or fl<bs[0]:bs=(fl,y,zz.max(),zz[1::2].mean()-zz[::2].mean())
    if nm=='cobalt' and sg<0:# qopqoqdagi chuqurcha ustiga
        zz=[-(bv.ray_cast(Vector((x,.80,-4)),Vector((0,0,1)))[0] or Vector((0,0,-2.2)))[2] for x in(-.36,.36)];bs=(0,.80,max(zz)-.01,-.03)
    if bs:
        _,y,zz,sl=bs;w,h=.26,.056;tl=np.clip(sl/.09,-.6,.6);a=[[-w*sg,y-h,sg*(zz+.012-tl*h)],[w*sg,y-h,sg*(zz+.012-tl*h)],[w*sg,y+h,sg*(zz+.012+tl*h)],[-w*sg,y+h,sg*(zz+.012+tl*h)]];pl.append((sg,a));print('  raqam',sg,round(y,2),round(zz,2))
for sg,a in pl:
    a=np.array(a);tq=a[[0,1,2,0,2,3]].reshape(2,3,3);u=np.array([[0,0],[1,0],[1,1],[0,1]],float)[[0,1,2,0,2,3]].reshape(2,3,2);n=np.zeros((2,3,3));n[...,2]=sg
    P=np.concatenate([P,tq]);N=np.concatenate([N,n]);uv=np.concatenate([uv,u]);col=np.concatenate([col,np.ones((2,3))]);tag=np.r_[tag,12,12];isw=np.r_[isw,0,0]
fn=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]);fn/=np.maximum(np.linalg.norm(fn,axis=1,keepdims=True),1e-12)
k=(N.mean(1)*fn).sum(1)<0;P[k]=P[k][:,[0,2,1]];N[k]=N[k][:,[0,2,1]];uv[k]=uv[k][:,[0,2,1]];fn[k]*=-1
# --- AO (nuqtaga) : takroriy nuqtalar birlashtiriladi
op=tag!=2;bv=BVHTree.FromPolygons(P[op].reshape(-1,3).tolist(),np.arange(op.sum()*3).reshape(-1,3).tolist());rng=np.random.default_rng(2);D=rng.normal(size=(22,3));D/=np.linalg.norm(D,axis=1,keepdims=True)
key=np.round(np.concatenate([P.reshape(-1,3)*60,N.reshape(-1,3)*3],1)).astype(int);_,ix,inv=np.unique(key,axis=0,return_index=True,return_inverse=True);inv=inv.ravel();ao=np.ones(len(ix));p_=P.reshape(-1,3)[ix];n_=N.reshape(-1,3)[ix];fl=fn[ix//3];n_=np.where((n_*fl).sum(1,keepdims=True)<-.2,-n_,n_)
for j in range(len(ix)):
    ao[j]=0
    for sg in((1,) if tag[ix[j]//3] in(8,7,0) else (1,-1)):
        nn=n_[j]*sg;o=p_[j]+nn*.012;h=0
        for d in D:
            e=d if d@nn>0 else -d
            a=bv.ray_cast(Vector(o),Vector(e),1.1)
            if a[0] is not None:h+=1-.6*a[3]/1.1
            elif e[1]<-.25 and o[1]<.8:h+=.45
        ao[j]=max(ao[j],1-h/len(D))
AO=np.clip(ao,.05,1)[inv].reshape(-1,3);print('  uch',len(P),'AO',len(ix),ao.mean().round(2),'turlar',{int(t):int((tag==t).sum()) for t in np.unique(tag)})
def save(n,k,off=(0,0,0),sc=1):
    a=dict(p=((P[k]-off)*sc).reshape(-1,3),n=N[k].reshape(-1,3),c=np.concatenate([np.repeat(col[k][:,None],3,1),np.repeat(tag[k],3).reshape(-1,3,1)],2).reshape(-1,4),u=uv[k].reshape(-1,2),o=AO[k].reshape(-1,1));np.savez(f'../gt/b/o/{n}.npz',**{q:v.astype('f4') for q,v in a.items()})
w=WC[0];yc=r0/ph;rf=(r0+yc)/2;sh=rf-yc;save(nm+'_g',isw==1,((w[0]+w[1])/2,yc,w[3]),np.array([1,ph,1])*rf/r0)
import os
P[...,1]+=sh
# haydovchi: bel va bosh (MakeHuman), chap o'rindiqda
zd={'damas':.72,'nexia':.12,'malibu':.18,'gentra':.10,'cobalt':.10,'spark':.02,'matiz':.05,'jiguli':-.02}[nm];o=np.load('../gt/b/o/odam_b.npz');q=o['p'][o['i']].reshape(-1,3,3) if 'i' in o.files else o['p'].reshape(-1,3,3);qn=(o['n'][o['i']] if 'i' in o.files else o['n']).reshape(-1,3,3);top=q[...,1].max();k=(q[...,1].min(1)>top-.72)&(np.abs(q[...,0]).max(1)<.27);q,qn=q[k],qn[k];y=q[...,1].mean(1)-top;fz=q[...,2].mean(1);cc=np.where(((y>-.25)&~((y>-.07)|(fz<-.0)&(y>-.2)))[:,None],[.42,.25,.17],np.where((y>-.25)[:,None],[.015,.012,.01],[.10,.13,.2]))
q=q+[.35 if nm not in('matiz','spark','damas') else .31,c['H']-.17-top+(0 if nm!='damas' else -.28),zd-np.median(q[...,2])];m=len(q)
P=np.concatenate([P,q]);N=np.concatenate([N,qn]);uv=np.concatenate([uv,np.full((m,3,2),.97)]);col=np.concatenate([col,cc]);tag=np.r_[tag,np.full(m,13)];isw=np.r_[isw,np.zeros(m,int)];AO=np.concatenate([AO,np.full((m,3),.7)])
save(nm,(isw==0)&(tag!=2));save(nm+'_o',(isw==0)&(tag==2));save(nm+'_f',(isw==0)&(tag!=13)&(tag!=8));g=[(a*1.0,zz) for a,zz in g];r0=rf
json.dump(dict(r=round(float(r0),3),yk=round(float(ph),3),g=[[round(float(a),3),round(float(r0),3),round(float(zz),3)] for a,zz in g],h=round(float(P[...,1].max()),2),l=c['L'],w=round(float(np.ptp(P[tag==1 if (tag==1).any() else tag==10][...,0])),2),tex=TX,src=c['s']),open(f'../gt/b/o/{nm}.json','w'));print('  ',open(f'../gt/b/o/{nm}.json').read())
