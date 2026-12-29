# Spark/Matiz: ichki qismlarsiz, silliq normal, rang -> nuqta rangi. Chiqish: o/<nom>.npz (pos,nor,col(rgb,paint),idx) kuzov va g'ildirak
import bpy,sys,os,numpy as np,re
from mathutils import Vector
from mathutils.bvhtree import BVHTree
src,name,L=sys.argv[-3],sys.argv[-2],float(sys.argv[-1])
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=os.path.abspath(src));bpy.context.view_layer.update()
im=bpy.data.images[0];iw,ih=im.size;px=np.array(im.pixels[:]).reshape(ih,iw,4)
def grp(o):
    while o:
        m=re.match(r'^(inside|rightwheel|leftwheel|rightseat|leftseat|bone68|chevrolet|daewoo|[ABCD]_\d)',o.name)
        if m:return m[1][0] if m[1][0] in 'ABCD' else m[1]
        o=o.parent
    return 'body'
P=[];U=[];K=[]
for o in bpy.data.objects:
    if o.type!='MESH':continue
    g=grp(o)
    if g in('inside','rightseat','leftseat','bone68'):continue
    m=o.data;m.calc_loop_triangles();M=np.array(o.matrix_world);v=np.array([q.co[:] for q in m.vertices]);v=v@M[:3,:3].T+M[:3,3];uv=m.uv_layers.active.data
    for t in m.loop_triangles:P.append(v[list(t.vertices)]);U.append([uv[i].uv[:] for i in t.loops]);K.append(g)
P=np.array(P);U=np.array(U);K=np.array(K);c=U.mean(1)%1;C=px[(c[:,1]*ih).astype(int)%ih,(c[:,0]*iw).astype(int)%iw];ok=C[:,3]>.5;ar=np.linalg.norm(np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]),axis=1);ok&=ar>1e-6*ar.max();P,C,K,ar=P[ok],C[ok],K[ok],ar[ok]
b=K=='body';q=P[b].reshape(-1,3);lo,hi=np.percentile(q,.1,0),np.percentile(q,99.9,0);s=L/(hi[1]-lo[1]);cx=(lo+hi)/2;z0=P[:,:,2].min();P=(P-[cx[0],cx[1],z0])*s
P=np.stack([P[...,0],P[...,2],P[...,1]],-1);P=P[:,[0,2,1]]  # x o'ng, y tepa, z oldinga (y_blender=old)
n=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]);n/=np.linalg.norm(n,axis=1,keepdims=True)
# bo'yoq rangi = eng ko'p uchraydigan to'q bo'lmagan rang
pb=C[b,:3];sat=pb.max(1)-pb.min(1);k=sat>.06;key=(pb[k]*12).round().astype(int);u,ix,cn=np.unique(key,axis=0,return_inverse=True,return_counts=True);w=np.bincount(ix.ravel(),ar[b][k]);pc=u[w.argmax()]/12;print(name,'boyoq',pc,'uch',len(P),'balandlik',P[...,1].max())
hue=lambda a:(a-a.min(-1,keepdims=True))/np.maximum(a.max(-1,keepdims=True)-a.min(-1,keepdims=True),1e-3)
paint=(np.abs(hue(C[:,:3])-hue(pc[None])).max(1)<.45)&((C[:,:3].max(1)-C[:,:3].min(1))>.05)&~np.isin(K,list('ABCD'))
cen=P.mean(1);body=~np.isin(K,list('ABCD'))
# salon oynasi: beldan yuqori qismning qavariq qobig'i
import bmesh
bt=.98;q=P[body].reshape(-1,3);k=(q[:,1]>bt)&(q[:,1]<np.percentile(q[:,1],99.3)-.03)&(np.abs(q[:,0])<.70);q=q[k];bm=bmesh.new()
for v in q[::2]:bm.verts.new(v)
r=bmesh.ops.convex_hull(bm,input=bm.verts);bmesh.ops.triangulate(bm,faces=bm.faces);G=np.array([[v.co[:] for v in f.verts] for f in bm.faces]);g0=G.reshape(-1,3).mean(0);G=(G-g0)*[.955,.965,.965]+g0;gn=np.cross(G[:,1]-G[:,0],G[:,2]-G[:,0]);gn/=np.maximum(np.linalg.norm(gn,axis=1,keepdims=True),1e-9);print('oyna',len(G))
f=(gn*(G.mean(1)-g0)).sum(1)<0;G[f]=G[f][:,[0,2,1]];gn[f]*=-1
A=np.concatenate([P[body],G]);An=np.concatenate([n[body],gn]);tag=np.r_[np.where(paint[body],1,0),np.full(len(G),2)];col=np.concatenate([C[body,:3],np.tile([.02,.025,.03],(len(G),1))])
bv=BVHTree.FromPolygons(A.reshape(-1,3).tolist(),np.arange(len(A)*3).reshape(-1,3).tolist());rng=np.random.default_rng(1);D=rng.normal(size=(90,3));D/=np.linalg.norm(D,axis=1,keepdims=True);D=D[D[:,1]>-.35]
vis=np.zeros(len(A),bool)
for i in range(len(A)):
    for bw in((.34,.33,.33),(.8,.1,.1),(.1,.8,.1),(.1,.1,.8)):
        p=A[i][0]*bw[0]+A[i][1]*bw[1]+A[i][2]*bw[2];d=D[np.abs(D@An[i])>.12][:46]
        for e in d:
            sg=1 if e@An[i]>0 else -1
            if bv.ray_cast(Vector(p+An[i]*sg*.002),Vector(e))[0] is None:
                vis[i]=1
                if sg<0:A[i]=A[i][[0,2,1]];An[i]*=-1
                break
        if vis[i]:break
A,An,tag,col=A[vis],An[vis],tag[vis],col[vis];print('ko\'rinadigan',len(A))
from mathutils.kdtree import KDTree
ce=[];cw=[];cn=[]
for a,nn in zip(A,An):
    e=max(np.linalg.norm(a[0]-a[1]),np.linalg.norm(a[1]-a[2]),np.linalg.norm(a[2]-a[0]));m=min(7,int(e/.09)+1);w=np.linalg.norm(np.cross(a[1]-a[0],a[2]-a[0]))/2
    pts=[a[0]+(a[1]-a[0])*(i+.33)/m+(a[2]-a[0])*(j+.33)/m for i in range(m) for j in range(m-i)]
    for q in pts:ce.append(q);cw.append(w/len(pts));cn.append(nn)
cw=np.array(cw);cn=np.array(cn);kd=KDTree(len(ce))
for i,q in enumerate(ce):kd.insert(q,i)
kd.balance();N=np.zeros_like(A)
for i in range(len(A)):
    for j in range(3):
        h=[x[1] for x in kd.find_range(A[i][j],.17 if tag[i]==1 else .05)];nn=cn[h];w=cw[h]*np.clip(nn@An[i]-.45,0,1) if h else np.zeros(0)
        v=(nn*w[:,None]).sum(0) if len(h) else An[i];l=np.linalg.norm(v);N[i,j]=v/l if l>1e-9 else An[i]
def save(nm,A,N,col,tag):np.savez(f'o/{nm}.npz',p=A.reshape(-1,3).astype('f4'),n=N.reshape(-1,3).astype('f4'),c=np.repeat(np.c_[col,tag],3,0).astype('f4'))
save(name,A,N,col,tag);w=K=='A';W=P[w];wc=(W.reshape(-1,3).min(0)+W.reshape(-1,3).max(0))/2;print('g\'ildirak',{k:((P[K==k].reshape(-1,3).min(0)+P[K==k].reshape(-1,3).max(0))/2).round(3).tolist() for k in 'ABCD'},'r',np.ptp(W.reshape(-1,3),0)/2,len(W))
if wc[0]<0:W=W*[-1,1,1];W=W[:,[0,2,1]];wc=wc*[-1,1,1]
save(name+'_g',W-wc,np.repeat(np.cross(W[:,1]-W[:,0],W[:,2]-W[:,0])[:,None],3,1)/np.maximum(np.linalg.norm(np.cross(W[:,1]-W[:,0],W[:,2]-W[:,0]),axis=1),1e-9)[:,None,None],C[w,:3],np.zeros(w.sum()))
