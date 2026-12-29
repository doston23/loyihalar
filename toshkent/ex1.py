# binolar -> 3D
import pyarrow.parquet as pq,numpy as np,shapely,mapbox_earcut as ec,json
from shapely import from_wkb
LO,LA=69.2797,41.3113;kx=111320*np.cos(np.radians(LA));ky=111132
tr=lambda g:shapely.transform(g,lambda c:np.c_[(c[:,0]-LO)*kx,-(c[:,1]-LA)*ky])
rng=np.random.default_rng(5)
t=pq.read_table('building.parquet');p=pq.read_table('building_part.parquet')
G=tr(from_wkb(np.array(t['geometry'].to_pylist(),dtype=object)));P=tr(from_wkb(np.array(p['geometry'].to_pylist(),dtype=object)))
nm=[(n or {}).get('primary') or '' for n in t['names'].to_pylist()];H=t['height'].to_pylist();F=t['num_floors'].to_pylist();HP=t['has_parts'].to_pylist();CL=t['class'].to_pylist();UG=t['is_underground'].to_pylist();MH=t['min_height'].to_pylist()
A=shapely.area(G);C=shapely.centroid(G);cx,cz=shapely.get_x(C),shapely.get_y(C)
# bino qismi qaysi binoga tegishli
hp=np.array([bool(x) for x in HP]);tree=shapely.STRtree(G[hp]);hi=np.where(hp)[0];pc=shapely.point_on_surface(P);q=tree.query(pc,predicate='within');own={}
for a,b in zip(*q):own.setdefault(hi[b],[]).append(a)
skip=[i for i,n in enumerate(nm) if n in("O'zbekiston mehmonxonasi",'Ташкентская телебашня')]
src=[0,0,0];items=[]
def est(i):
    a=A[i];c=CL[i];r=shapely.minimum_rotated_rectangle(G[i]);e=np.array(r.exterior.coords) if r.geom_type=='Polygon' else None
    w=min(np.hypot(*(e[1]-e[0])),np.hypot(*(e[2]-e[1]))) if e is not None else 5
    if c in('garages','garage','carport','roof','shed','kiosk'):return 3.2
    if c in('house','detached'):return 4+rng.random()*3
    if c=='apartments':return 12.6+(rng.random()<.25)*rng.choice([15,0]) if w<18 else 27.5
    if a<330:return 3.4+rng.random()*3.2
    if 9<w<17 and a>520 and a/max(w,1)>38:return 12.8  # uzun turar joy: 4 qavat
    return 5+min(9,a**.5*.12)+rng.random()*3
P_h=p['height'].to_pylist();P_f=p['num_floors'].to_pylist();P_m=p['min_height'].to_pylist()
for i in range(len(G)):
    if i in skip or UG[i] or A[i]<12:continue
    done=False
    for k in own.get(i,[]):
        h=P_h[k] or (P_f[k]*3.3+1 if P_f[k] else None)
        if h:items.append((P[k],P_m[k] or 0,h,i));done=True
    if done:src[0]+=1;continue
    if H[i]:h=H[i];src[0]+=1
    elif F[i]:h=F[i]*3.15+1.2;src[1]+=1
    else:h=est(i);src[2]+=1
    items.append((G[i],MH[i] or 0,h,i))
print('balandlik: xaritadan',src[0],'qavatdan',src[1],'taxmin',src[2])
near=(np.hypot(cx,cz)<3000)|(np.hypot(cx-428,cz+3821)<2300)
roof=[];clut=[];pos=[];nor=[];uv=[];col=[];idx=[];n0=0;far=[]
for g,m,h,i in items:
    idv=int(rng.integers(1,255));kind=1 if h>40 else 0
    if not near[i] and h<30:
        r=shapely.minimum_rotated_rectangle(g)
        if r.geom_type!='Polygon':continue
        e=np.array(r.exterior.coords);a,b=e[1]-e[0],e[2]-e[1];c=r.centroid;k=min(1,(g.area/max(r.area,1))**.5)
        roof.append((c.x,c.y,np.hypot(*a)*k,np.hypot(*b)*k,np.arctan2(-a[1],a[0]),h,idv)) if k>.88 and h<17 else None;far.append((c.x,c.y,np.hypot(*a)*k,np.hypot(*b)*k,h,np.arctan2(-a[1],a[0]),idv));continue
    if m==0:
        q=shapely.minimum_rotated_rectangle(g)
        if q.geom_type=='Polygon':
            e=np.array(q.exterior.coords);a,b=e[1]-e[0],e[2]-e[1];c=q.centroid
            if g.area/max(q.area,1)>.80 and min(np.hypot(*a),np.hypot(*b))<19 and h<17:roof.append((c.x,c.y,np.hypot(*a),np.hypot(*b),np.arctan2(-a[1],a[0]),h,idv))
            elif g.area>260 and h>5:
                x0,y0,x1,y1=g.bounds;an=np.arctan2(-a[1],a[0]);gi=shapely.buffer(g,-2.5)
                for _ in range(int(min(60,g.area/70))):
                    x,y=rng.uniform(x0,x1),rng.uniform(y0,y1)
                    if shapely.contains_xy(gi,x,y):big=rng.random()<.12;clut.append((x,y,*( (rng.uniform(3,6),rng.uniform(3,5),rng.uniform(2,3)) if big else (rng.uniform(.9,2.2),rng.uniform(.8,1.5),rng.uniform(.7,1.5))),an,h))
    for pg in(g.geoms if g.geom_type=='MultiPolygon' else [g]):
        pg=shapely.simplify(pg,.45);
        if pg.geom_type!='Polygon' or pg.is_empty:continue
        pg=shapely.geometry.polygon.orient(pg);rs=[np.array(r.coords)[:-1] for r in[pg.exterior,*pg.interiors]]
        for r in rs:
            nx=np.roll(r,-1,0);d=nx-r;L=np.hypot(d[:,0],d[:,1]);ok=L>.05;r,nx,d,L=r[ok],nx[ok],d[ok],L[ok];N=np.c_[d[:,1],-d[:,0]]/L[:,None];s=np.r_[0,np.cumsum(L)[:-1]]
            for j in range(len(r)):
                a,b=r[j],nx[j];pos+=[a[0],m,a[1],b[0],m,b[1],b[0],h,b[1],a[0],h,a[1]];nor+=[N[j,0],0,N[j,1]]*4;uv+=[s[j],L[j],s[j]+L[j],L[j],s[j]+L[j],L[j],s[j],L[j]]
                col+=[idv,kind]*4;idx+=[n0,n0+2,n0+1,n0,n0+3,n0+2];n0+=4
        v=np.concatenate(rs);tri=ec.triangulate_float64(v,np.cumsum([len(r) for r in rs]).astype(np.uint32))
        for x in v:pos+=[x[0],h,x[1]];nor+=[0,1,0];uv+=[0,0];col+=[idv,kind]
        idx+=(tri+n0).tolist();n0+=len(v)
np.array(pos,'<f4').tofile('d/p.bin');np.array(nor,'<f4').tofile('d/n.bin');np.array(uv,'<f4').tofile('d/u.bin');np.array(col,'u1').tofile('d/c.bin');np.array(idx,'<u4').tofile('d/i.bin');np.array(far,'<f4').tofile('d/far.bin')
print('nuqta',n0,'uchburchak',len(idx)//3,'uzoq',len(far))

np.array(roof,'<f4').tofile('d/roof.bin');np.array(clut,'<f4').tofile('d/clut.bin');print('tom',len(roof),'jihoz',len(clut))
