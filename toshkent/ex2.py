# yo'llar, bog'lar, suv, daraxtlar, tog'lar
import pyarrow.parquet as pq,numpy as np,shapely,json
from shapely import from_wkb
from PIL import Image,ImageDraw,ImageFilter
LO,LA=69.2797,41.3113;kx=111320*np.cos(np.radians(LA));ky=111132;rng=np.random.default_rng(3)
tr=lambda g:shapely.transform(g,lambda c:np.c_[(c[:,0]-LO)*kx,-(c[:,1]-LA)*ky])
rd=lambda f:(lambda t:(t,tr(from_wkb(np.array(t['geometry'].to_pylist(),dtype=object)))))(pq.read_table(f+'.parquet'))
s,sg=rd('segment');cl=s['class'].to_pylist();st=s['subtype'].to_pylist();wr=s['width_rules'].to_pylist();ar=s['access_restrictions'].to_pylist();fl=s['road_flags'].to_pylist() if 'road_flags' in s.column_names else [None]*len(cl)
W=dict(motorway=15,trunk=15,primary=13,secondary=10,tertiary=8,unclassified=7,residential=6,living_street=5,service=4,pedestrian=6,footway=2.2,path=1.6,cycleway=2,steps=2.5)
R=[]
for i,c in enumerate(cl):
    if st[i]!='road' or c not in W:continue
    tun=any('is_tunnel' in (f['values'] or []) for f in (fl[i] or []))
    if tun:continue
    ow=any((a.get('when') or {}).get('heading')=='backward' and a['access_type']=='denied' for a in(ar[i] or []))
    w=(wr[i] or [{}])[0].get('value') or W[c]*(1 if ow or c not in('trunk','primary','secondary') else 1.35);w=min(w,30)
    for g in(sg[i].geoms if sg[i].geom_type=='MultiLineString' else [sg[i]]):R.append((c,w,ow,np.array(shapely.simplify(g,.25).coords)))
big=('trunk','primary','secondary','tertiary')
print("yo'llar",len(R),'katta',sum(r[0] in big for r in R),'bir tomonlama',sum(r[2] for r in R))
json.dump([[big.index(c),round(w,1),int(o),np.round(v,1).ravel().tolist()] for c,w,o,v in R if c in big],open('d/r.json','w'))
u,ug=rd('land_use');uc=u['class'].to_pylist();us=u['subtype'].to_pylist();l,lg=rd('land');lc=l['class'].to_pylist();w_,wg=rd('water')
gr=[g for g,c in zip(ug,uc) if c in('park','garden','grass','village_green','recreation_ground','meadow','flowerbed','golf_course')]+[g for g,c in zip(lg,lc) if c in('wood','forest','grassland','scrub','grass')]
wd=[g for g,c in zip(lg,lc) if c in('wood','forest')]+[g for g,c in zip(ug,uc) if c in('park','garden')]
pv=[g for g,c in zip(ug,uc) if c in('pedestrian','plaza')]
polys=lambda gs:[p for g in gs if g is not None for p in(g.geoms if hasattr(g,'geoms') else [g]) if p.geom_type=='Polygon']
def ras(x0,z0,size,px,fn):
    k=px/size;f=lambda c:[((x-x0)*k,(y-z0)*k) for x,y in np.array(c)[:,:2]]
    def im():return Image.new('L',(px,px),0)
    g=im();d=ImageDraw.Draw(g)
    for p in polys(gr):
        d.polygon(f(p.exterior.coords),255)
        for h in p.interiors:d.polygon(f(h.coords),0)
    wa=im();d=ImageDraw.Draw(wa)
    for p in polys(wg):
        d.polygon(f(p.exterior.coords),255)
        for h in p.interiors:d.polygon(f(h.coords),0)
    for q in wg:
        if q.geom_type=='LineString':d.line(f(q.coords),255,max(1,int(5*k)))
    pa=im();d=ImageDraw.Draw(pa)
    for p in polys(pv):d.polygon(f(p.exterior.coords),255)
    gl=im();d=ImageDraw.Draw(gl)
    for c,w,o,v in R:
        if c in('footway','path','steps','cycleway','pedestrian'):
            if k>1:ImageDraw.Draw(pa).line(f(v),235,max(1,int(w*k)))
        else:
            if c not in big:ImageDraw.Draw(pa).line(f(v),120,max(1,round(w*k)))
            d.line(f(v),{0:255,1:255,2:220,3:170}.get(big.index(c) if c in big else 9,70),max(1,round((w+(8 if c in big else 0))*k)))
    gl=gl.filter(ImageFilter.GaussianBlur(9*k));Image.merge('RGBA',(gl,g,wa,pa.filter(ImageFilter.GaussianBlur(.4)))).convert('RGBA').tobytes()
    open(fn,'wb').write(np.dstack([np.array(q) for q in(gl,g,wa,pa)]).astype('u1').tobytes())
    Image.merge('RGB',(gl,g,wa)).resize((700,700)).save(fn+'.jpg')
ras(-9216,-10700,18432,6144,'d/g1.bin');ras(-1024,-1024,2048,5120,'d/g2.bin');ras(428-1024,-3821-1024,2048,5120,'d/g3.bin')
# daraxtlar: xaritadagi yakka daraxtlar + bog' ichida
T=[]
for g,c in zip(lg,lc):
    if g.geom_type=='Point' and c=='tree':T.append((g.x,g.y,1))
    if c=='tree_row' and g.geom_type=='LineString':
        for q in np.arange(0,g.length,8):a=g.interpolate(q);T.append((a.x,a.y,1))
n1=len(T);b,bg=rd('building');bt=shapely.STRtree(bg);rl=[shapely.LineString(v).buffer(w/2+1.6) for c,w,o,v in R if len(v)>1 and c not in('path','footway')];rt=shapely.STRtree(rl)
Q=[]
for p in polys(wd):
    c=p.centroid
    if min(np.hypot(c.x,c.y),np.hypot(c.x-428,c.y+3821))>4200 and p.area<9000:continue
    x0,y0,x1,y1=p.bounds;sp=8.5 if np.hypot(c.x,c.y)<2500 or np.hypot(c.x-428,c.y+3821)<1500 else 13
    X,Y=np.meshgrid(np.arange(x0,x1,sp),np.arange(y0,y1,sp));q=np.c_[X.ravel(),Y.ravel()]+rng.uniform(-sp*.42,sp*.42,(X.size,2));k=shapely.contains_xy(p,q[:,0],q[:,1])&(rng.random(len(q))<.72);Q.append(q[k])
# ko'cha bo'yi daraxtlari
for c,w,o,v in R:
    if c in big and len(v)>1:
        L=shapely.LineString(v)
        if min(np.hypot(*v[0]),np.hypot(v[0][0]-428,v[0][1]+3821))>4500:continue
        for sd in((1,) if o else (1,-1)):
            f=L.offset_curve(-sd*(w/2+4.5))
            if f.geom_type=='LineString' and f.length>10:Q.append(np.array([f.interpolate(a+rng.uniform(-2,2)).coords[0] for a in np.arange(4,f.length,9.5)]))
Q=np.concatenate(Q);pt=shapely.points(Q);bad=np.zeros(len(Q),bool);bad[bt.query(pt,predicate='dwithin',distance=2.2)[0]]=1;bad[rt.query(pt,predicate='within')[0]]=1;Q=Q[~bad]
T=np.array(T+[(x,y,0) for x,y in Q],'<f4');T=T[~((np.hypot(T[:,0],T[:,1])<185)&(T[:,2]==0))];T.tofile('d/t.bin');print('daraxt: xaritada',n1,'jami',len(T))
# tog'lar (haqiqiy balandlik)
import math
Z=9;TX=range(354,359);TY=range(189,194);D=np.vstack([np.hstack([(lambda a:a[...,0]*256.+a[...,1]+a[...,2]/256-32768)(np.array(Image.open(f'dem/{x}-{y}.png').convert('RGB')).astype(float)) for x in TX]) for y in TY])
print('dem',D.shape,D.max());N=2**Z*256;g=[]
az=np.radians(np.arange(-70,130,.12));dist=np.r_[np.arange(16000,60000,450),np.arange(60000,150000,900)]
hh=np.zeros((len(dist),len(az)))
for i,r in enumerate(dist):
    lon=LO+r*np.sin(az)/kx;lat=LA+r*np.cos(az)/ky;px=(lon+180)/360*N-354*256;s_=np.sin(np.radians(lat));py=(.5-np.log((1+s_)/(1-s_))/(4*math.pi))*N-189*256
    ok=(px>=0)&(px<D.shape[1]-2)&(py>=0)&(py<D.shape[0]-2);a,b_=np.clip(px,0,D.shape[1]-2),np.clip(py,0,D.shape[0]-2);i0,j0=a.astype(int),b_.astype(int);fx,fy=a-i0,b_-j0
    e=D[j0,i0]*(1-fx)*(1-fy)+D[j0,i0+1]*fx*(1-fy)+D[j0+1,i0]*(1-fx)*fy+D[j0+1,i0+1]*fx*fy;hh[i]=np.where(ok,e,300)
json.dump(dict(na=len(az),nd=len(dist),a0=float(az[0]),da=float(az[1]-az[0]),dist=dist.tolist()),open('d/m.json','w'));hh.astype('<f4').tofile('d/m.bin')
an=(hh-450-dist[:,None]**2/(2*6371000*1.15))/dist[:,None];k=an.max(0);
for d in range(-60,121,15):j=np.argmin(abs(np.degrees(az)-d));print(d,'°',round(math.degrees(k[j]),2),end=' | ')
fw=[]
for c,w,o,v in R:
    if c in('footway','pedestrian','path') and len(v)>1 and min(np.hypot(*v[0]),np.hypot(v[0][0]-428,v[0][1]+3821))<1100:
        L=shapely.LineString(v)
        for q in np.arange(8,L.length,19):a=L.interpolate(q);fw.append((a.x,a.y))
np.array(fw,'<f4').tofile('d/fw.bin');print('yolak chiroq',len(fw))

# hovli daraxtlari (taxminiy)
Y=rng.uniform(-3600,3600,(150000,2));Y=np.concatenate([Y,rng.uniform(-2600,2600,(80000,2))+[428,-4600]])
pt=shapely.points(Y);bad=np.zeros(len(Y),bool);bad[bt.query(pt,predicate='dwithin',distance=1.8)[0]]=1;bad[rt.query(pt,predicate='within')[0]]=1
op=shapely.STRtree(polys(gr)+polys(wg)+polys(pv));bad[op.query(pt,predicate='within')[0]]=1;hd=np.array([shapely.LineString(v).buffer(1.5) for c,w,o,v in R if c in('footway','path') and len(v)>1],dtype=object);bad[shapely.STRtree(hd).query(pt,predicate='within')[0]]=1
near=bt.query(pt,predicate='dwithin',distance=22)[0];nb=np.zeros(len(Y),bool);nb[near]=1
Y=Y[~bad&nb&(np.hypot(*Y.T)>200)];Y=Y[rng.random(len(Y))<.75];Y.astype('<f4').tofile('d/y.bin');print('hovli daraxti',len(Y))
from PIL import Image as I2
for n,p in(('g1',6144),('g2',5120),('g3',5120)):
    a=np.fromfile(f'd/{n}.bin','u1').reshape(p,p,4);I2.fromarray(a[...,1:]).save(f'd/{n}.png',compress_level=1)
