# O'yin xaritasi: OpenStreetMap/Overture -> map.json + yer.jpg
import pyarrow.parquet as pq,numpy as np,shapely,json
from shapely import from_wkb
from PIL import Image,ImageDraw,ImageFilter
D='../../xar/';LO,LA=69.2797,41.3113;kx=111320*np.cos(np.radians(LA));ky=111132;rng=np.random.default_rng(5)
X0,X1,Z0,Z1=-750,1150,-4450,950;BX=shapely.box(X0,Z0,X1,Z1);BX2=shapely.box(X0-150,Z0-150,X1+150,Z1+150)
tr=lambda g:shapely.transform(g,lambda c:np.c_[(c[:,0]-LO)*kx,-(c[:,1]-LA)*ky])
rd=lambda f:(lambda t:(t,tr(from_wkb(np.array(t['geometry'].to_pylist(),dtype=object)))))(pq.read_table(D+f+'.parquet'))
polys=lambda gs:[p for g in gs if g is not None for p in(g.geoms if hasattr(g,'geoms') else [g]) if p.geom_type=='Polygon' and not p.is_empty]
R1=lambda a:np.round(np.asarray(a)[:-1],1).ravel().tolist()
t,G=rd('building');p,P=rd('building_part');nm=[(n or {}).get('primary') or '' for n in t['names'].to_pylist()];col=lambda t,k:t[k].to_pylist()
H,F,CL,UG,HP=(col(t,k) for k in('height','num_floors','class','is_underground','has_parts'));PH,PF,PM=(col(p,k) for k in('height','num_floors','min_height'))
hp=np.array([bool(x) for x in HP]);hi=np.where(hp)[0];tree=shapely.STRtree(G[hp]);own={}
for a,b in zip(*tree.query(shapely.point_on_surface(P),predicate='within')):own.setdefault(hi[b],[]).append(a)
def est(g,c):
    a=g.area;r=shapely.minimum_rotated_rectangle(g);e=np.array(r.exterior.coords);w=min(np.hypot(*(e[1]-e[0])),np.hypot(*(e[2]-e[1])))
    if c in('garages','garage','carport','roof','shed','kiosk'):return 3.2
    if c in('house','detached'):return 4+rng.random()*3
    if c=='apartments':return 12.6+(rng.random()<.25)*rng.choice([15,0]) if w<18 else 27.5
    if a<330:return 3.4+rng.random()*3.2
    if 9<w<17 and a>520 and a/max(w,1)>38:return 12.8
    return 5+min(9,a**.5*.12)+rng.random()*3
B=[];SOL=[]
for i,g in enumerate(G):
    if UG[i] or g.area<16 or nm[i] in("O'zbekiston mehmonxonasi",'Ташкентская телебашня') or not BX.contains(g.centroid):continue
    L=[]
    for k in own.get(i,[]):
        h=PH[k] or (PF[k]*3.3+1 if PF[k] else None)
        if h:L.append((P[k],PM[k] or 0,h))
    if not L:L=[(g,0,H[i] or (F[i]*3.15+1.2 if F[i] else est(g,CL[i])))]
    for q,m,h in L:
        for s in polys([shapely.simplify(q,.8)]):
            if s.area<14:continue
            s=shapely.geometry.polygon.orient(s);B.append([round(float(m),1),round(float(h),1),int(rng.integers(0,255)),R1(s.exterior.coords)]+[R1(r.coords) for r in s.interiors if shapely.Polygon(r).area>30])
            if m<2.5:SOL.append(s)
print('bino',len(B),'nuqta',sum(len(b[3])//2 for b in B))
s,sg=rd('segment');cl,st,wr,ar,fl=(col(s,k) for k in('class','subtype','width_rules','access_restrictions','road_flags'))
W=dict(motorway=15,trunk=15,primary=13,secondary=10,tertiary=8,unclassified=7,residential=6,living_street=5,service=4,pedestrian=6,footway=2.2,path=1.6,cycleway=2,steps=2.5)
RO=[];FW=[];cn=col(s,'connectors');names=[(n or {}).get('primary') or '' for n in col(s,'names')]
for i,c in enumerate(cl):
    if st[i]!='road' or c not in W or not sg[i].intersects(BX2):continue
    if any('is_tunnel' in (f['values'] or []) for f in(fl[i] or [])):continue
    ow=any((a.get('when') or {}).get('heading')=='backward' and a['access_type']=='denied' for a in(ar[i] or []))
    w=(wr[i] or [{}])[0].get('value') or W[c]*(1 if ow or c not in('trunk','primary','secondary') else 1.35);w=min(w,30)
    g=shapely.intersection(sg[i],BX2)
    for q in(g.geoms if hasattr(g,'geoms') else [g]):
        if q.geom_type!='LineString' or q.length<3:continue
        v=np.round(np.array(shapely.simplify(q,.3).coords),1)
        if c in('pedestrian','footway','path','cycleway','steps'):FW.append([round(w,1),v.ravel().tolist()])
        else:RO.append([['motorway','trunk','primary','secondary','tertiary','unclassified','residential','living_street','service'].index(c),round(max(w,4),1),int(ow),v.ravel().tolist(),names[i]])
print("yo'l",len(RO),'yolak',len(FW))
u,ug=rd('land_use');uc=col(u,'class');l,lg=rd('land');lc=col(l,'class');w_,wg=rd('water')
gr=[g for g,c in zip(ug,uc) if c in('park','garden','grass','village_green','recreation_ground','meadow','flowerbed','golf_course')]+[g for g,c in zip(lg,lc) if c in('wood','forest','grassland','scrub','grass')];pv=[g for g,c in zip(ug,uc) if c in('pedestrian','plaza')]
SX,SZ=2048,4096;im=lambda:Image.new('L',(SX,SZ),0);f=lambda c:[((x-X0)*SX/(X1-X0),(y-Z0)*SZ/(Z1-Z0)) for x,y in np.array(c)[:,:2]]
def ras(gs,w=0):
    a=im();d=ImageDraw.Draw(a)
    for q in polys(gs):
        if not q.intersects(BX):continue
        d.polygon(f(q.exterior.coords),255)
        for r in q.interiors:d.polygon(f(r.coords),0)
    if w:
        for q in gs:
            if q.geom_type=='LineString' and q.intersects(BX):d.line(f(q.coords),255,w)
    return a.filter(ImageFilter.GaussianBlur(.7))
Image.merge('RGB',(ras(pv),ras(gr),ras(wg,5))).save('../web/yer.jpg',quality=82)
WT=[R1(shapely.simplify(q,.8).exterior.coords) for q in polys([shapely.intersection(g,BX) for g in wg if g.geom_type!='LineString']) if q.area>60]
T=np.fromfile(D+'d/t.bin','<f4').reshape(-1,3);Y=np.fromfile(D+'d/y.bin','<f4').reshape(-1,2);T=np.concatenate([T[:,:2],Y[rng.random(len(Y))<.6]]);T=T[(T[:,0]>X0)&(T[:,0]<X1)&(T[:,1]>Z0)&(T[:,1]<Z1)]
T=T[np.hypot(T[:,0]-428,T[:,1]+3821)>60]
rl=shapely.STRtree([shapely.LineString(np.array(r[3]).reshape(-1,2)).buffer(r[1]/2+1.2) for r in RO]+SOL+[shapely.Polygon([(198,-50),(275,-50),(275,45),(198,45)])]);pt=shapely.points(T);bad=np.zeros(len(T),bool);bad[rl.query(pt,predicate='within')[0]]=1;T=T[~bad];print('daraxt',len(T))
fb=np.fromfile(D+'d/far.bin','<f4').reshape(-1,7);o=~((fb[:,0]>X0)&(fb[:,0]<X1)&(fb[:,1]>Z0)&(fb[:,1]<Z1));fb=fb[o];
json.dump(dict(bx=[X0,X1,Z0,Z1],B=B,R=RO,F=FW,W=WT,T=np.round(T,1).ravel().tolist()),open('../web/map.json','w'),separators=(',',':'),ensure_ascii=False)
# uzoq: maydondan tashqaridagi binolar (past detal) 
L=[]
for i,g in enumerate(G):
    if g.area<150 or UG[i]:continue
    c=g.centroid
    if BX.contains(c) or not(-2600<c.x<3000 and -6200<c.y<2700):continue
    r=shapely.minimum_rotated_rectangle(g);e=np.array(r.exterior.coords);a,b=e[1]-e[0],e[2]-e[1];k=min(1,(g.area/r.area)**.5);h=H[i] or (F[i]*3.15+1.2 if F[i] else est(g,CL[i]))
    if g.area<350 and h<12:continue
    L+=[round(float(v),1) for v in(c.x,c.y,np.hypot(*a)*k,np.hypot(*b)*k,h)]+[round(float(np.arctan2(-a[1],a[0])),2)]
json.dump(L,open('../web/uzoq.json','w'),separators=(',',':'));print('uzoq',len(L)//6)
M=json.load(open(D+'d/m.json'));h=np.fromfile(D+'d/m.bin','<f4').reshape(M['nd'],M['na']);d=np.array(M['dist']);el=(h-450-d[:,None]**2/(2*6371000*1.15))/d[:,None];az=np.degrees(M['a0']+M['da']*np.arange(M['na']));j=el.argmax(0);json.dump([[round(float(a),1),round(float(el[k,i]),4),int(h[k,i])] for i,(a,k) in enumerate(zip(az,j)) if i%4==0],open('../web/tog.json','w'),separators=(',',':'))
