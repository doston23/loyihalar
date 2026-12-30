# Butun Toshkent: Overture/OpenStreetMap -> shahar.json (yo'llar, uzoq binolar, nomlar) + h_i_j.json/jpg (hududlar)
import pyarrow.parquet as pq,numpy as np,shapely,json,time,os,sys
from shapely import from_wkb
from PIL import Image,ImageDraw,ImageFilter
D='../../sh/';OUT='../web/sh/';os.makedirs(OUT,exist_ok=True);LO,LA=69.2797,41.3113;kx=111320*np.cos(np.radians(LA));ky=111132;rng=np.random.default_rng(5);t0=time.time()
log=lambda *a:print(round(time.time()-t0),*a,flush=True)
tr=lambda g:shapely.transform(g,lambda c:np.c_[(c[:,0]-LO)*kx,-(c[:,1]-LA)*ky])
def rd(f,cols=None):
    t=pq.read_table(D+f+'.parquet',columns=cols and cols+['geometry']);return t,tr(from_wkb(np.array(t['geometry'].to_pylist(),dtype=object)))
polys=lambda gs:[p for g in gs if g is not None for p in(g.geoms if hasattr(g,'geoms') else [g]) if p.geom_type=='Polygon' and not p.is_empty]
col=lambda t,k:t[k].to_pylist()
nom=lambda t:[((n or {}).get('primary') or '').replace('Ташкент-Товарный','Toshkent-Tovar') for n in t['names'].to_pylist()]
# --- shahar chegarasi
a,ag=rd('division_area');an=nom(a);ast=a['subtype'].to_pylist()
CITY=[g for g,n,s in zip(ag,an,ast) if n=='Toshkent' and s=='region'][0];ZONE=shapely.simplify(CITY.buffer(350),20);shapely.prepare(ZONE)
CH=270;RC=10;RS=CH*RC
b=ZONE.bounds;X0=int(np.floor(b[0]/CH)*CH);Z0=int(np.floor(b[1]/CH)*CH);NI=int(np.ceil((b[2]-X0)/RS));NJ=int(np.ceil((b[3]-Z0)/RS));X1=X0+NI*RS;Z1=Z0+NJ*RS;NX=NI*RC;NZ=NJ*RC
log('dunyo',X0,X1,Z0,Z1,'hudud',NI,NJ,'maydon km2',round(CITY.area/1e6))
ck=lambda x,z:np.clip(((np.asarray(x)-X0)//CH).astype(int),0,NX-1)+NX*np.clip(((np.asarray(z)-Z0)//CH).astype(int),0,NZ-1)
def dl(c,ox,oz):# dm, farqlar
    v=np.round((np.asarray(c)-[ox,oz])*10).astype(int);return np.concatenate([v[:1],np.diff(v,axis=0)]).ravel().tolist()
class Reg(dict):
    def __missing__(s,k):s[k]=dict(B=[],S=[],F=[],T=[]);return s[k]
RG=Reg();rk=lambda x,z:(int(min(NI-1,max(0,(x-X0)//RS))),int(min(NJ-1,max(0,(z-Z0)//RS))));ro=lambda k:(X0+k[0]*RS,Z0+k[1]*RS)
# --- yo'llar
s,sg=rd('segment',['names','class','subtype','width_rules','access_restrictions','road_flags','connectors']);cl,st,wr,ar,fl,cn=(col(s,k) for k in('class','subtype','width_rules','access_restrictions','road_flags','connectors'));sn=nom(s)
W=dict(motorway=15,trunk=15,primary=13,secondary=10,tertiary=8,unclassified=7,residential=6,living_street=5,service=4,pedestrian=6,footway=2.2,path=1.6,cycleway=2,steps=2.5);RCL=['motorway','trunk','primary','secondary','tertiary','unclassified','residential','living_street','service']
CP={};use={};c_,cg=rd('connector',['id']);ids=c_['id'].to_pylist();cxy=np.round(shapely.get_coordinates(cg),1);CP=dict(zip(ids,map(tuple,cxy)));ok=shapely.intersects(ZONE,sg)
tun=[any('is_tunnel' in (f['values'] or []) for f in(x or [])) for x in fl]
SEL=[i for i,c in enumerate(cl) if st[i]=='road' and c in W and ok[i] and not(tun[i] and(c not in RCL[:6] or sg[i].length>450))]
for i in SEL:
    if cl[i] in RCL[:8]:
        for q in cn[i] or []:use[q['connector_id']]=use.get(q['connector_id'],0)+1
R=[];NM={'':0};SV=0;roads=[]
from shapely.ops import substring
for i in SEL:
    c=cl[i];g=sg[i];ci=RCL.index(c) if c in RCL else 9
    ow=any((a.get('when') or {}).get('heading')=='backward' and a['access_type']=='denied' for a in(ar[i] or []))
    w=min(30,(wr[i] or [{}])[0].get('value') or W[c]*(1 if ow or c not in('trunk','primary','secondary') else 1.35))
    if ci<=7:
        w=max(w,4 if ci==7 else 5);cs=sorted((q['at'],q['connector_id']) for q in cn[i] or [] if q['connector_id'] in CP);cut=[(0.,cs[0][1] if cs and cs[0][0]<1e-6 else None)]+[(a,k) for a,k in cs if 1e-6<a<1-1e-6 and use.get(k,0)>1]+[(1.,cs[-1][1] if cs and cs[-1][0]>1-1e-6 else None)]
        for(a0,k0),(a1,k1) in zip(cut,cut[1:]):
            q=substring(g,a0,a1,normalized=True) if len(cut)>2 else g
            if q.geom_type!='LineString':continue
            v=np.array(shapely.simplify(q,.25).coords)[:,:2]
            if k0 in CP:v[0]=CP[k0]
            if k1 in CP:v[-1]=CP[k1]
            v=np.round(v,1);v=v[np.r_[True,np.any(np.diff(v,axis=0)!=0,axis=1)]]
            if len(v)<2:continue
            n=NM.setdefault(sn[i],len(NM));R.append([ci,round(w*10),int(ow),n]+dl(v,X0,Z0));roads.append((v,w,ci))
    else:
        v=np.round(np.array(shapely.simplify(g,.3).coords)[:,:2],1)
        if g.length<3:continue
        # uzun yo'laklar hududlar bo'yicha
        m=v[len(v)//2];k=rk(*m);ox,oz=ro(k);SV+=1;RG[k]['S' if ci==8 else 'F'].append([int(ck(*m)),round(max(w,4 if ci==8 else 1.6)*10)]+dl(v,ox,oz))
        if ci==8:roads.append((v,w,8))
log("yo'l",len(R),'kichik',SV,'uzunlik km',round(sum(shapely.LineString(v).length for v,w,c in roads if c<8)/1000))
# --- binolar
t,G=rd('building',['names','height','num_floors','class','is_underground','has_parts','roof_shape']);RSH=t['roof_shape'].to_pylist();col=lambda t,k:t[k].to_pylist()
nm=nom(t);H,F,CL,UG,HP=(col(t,k) for k in('height','num_floors','class','is_underground','has_parts'));p,P=rd('building_part');PH,PF,PM=(col(p,k) for k in('height','num_floors','min_height'))
cen=shapely.centroid(G);cx,cz=shapely.get_x(cen),shapely.get_y(cen);AR=shapely.area(G);inz=shapely.contains_xy(ZONE,cx,cz);log('bino',len(G),'zonada',inz.sum())
hp=np.array([bool(x) for x in HP]);hi=np.where(hp)[0];own={}
for a_,b_ in zip(*shapely.STRtree(G[hp]).query(shapely.point_on_surface(P),predicate='within')):own.setdefault(hi[b_],[]).append(a_)
MR=shapely.minimum_rotated_rectangle(G);r01=rng.random(len(G));r02=rng.random(len(G))
def rect(i):
    r=MR[i]
    if r.geom_type!='Polygon':return None
    e=np.array(r.exterior.coords);return e[1]-e[0],e[2]-e[1]
def est(i,w,L):
    a,c=AR[i],CL[i]
    if c in('garages','garage','carport','roof','shed','kiosk','greenhouse'):return 3.2
    if c in('house','detached'):return 4+r01[i]*3
    if c=='apartments':return 12.6+(r01[i]<.25)*(15 if r02[i]<.5 else 0) if w<18 else 27.5
    if a<330:return 3.4+r01[i]*3.2
    if 9<w<17 and a>520 and a/max(w,1)>38:return 12.8
    return 5+min(9,a**.5*.12)+r01[i]*3
SG=shapely.simplify(G,.7)
# yo'l ustiga chiqib qolgan binolar kesiladi
YB=np.array([shapely.LineString(v).buffer(w/2+.35,cap_style='flat',quad_segs=2) for v,w,c in roads if c<8]);bi,yi=shapely.STRtree(YB).query(SG,predicate='intersects');KES={}
for a_,b_ in zip(bi,yi):KES.setdefault(a_,[]).append(b_)
log('kesiladigan',len(KES))
def kes(q,i):
    c=shapely.difference(q,shapely.union_all(YB[KES[i]]));P_=[shapely.simplify(x.buffer(-.4).buffer(.4,join_style='mitre'),.5) for x in polys([c])];return [y for x in P_ for y in polys([x]) if y.area>14]
FAR=[];nB=0;SOL=[]
for i in np.where(inz)[0]:
    if UG[i] or AR[i]<18 or nm[i] in("O'zbekiston mehmonxonasi",'Ташкентская телебашня','Toshkent teleminorasi') or(AR[i]<60 and not H[i] and r02[i]<.25):continue
    e=rect(i)
    if e is None:continue
    A,B_=e;la,lb=np.hypot(*A),np.hypot(*B_);w=min(la,lb);h0=H[i] or (F[i]*3.15+1.2 if F[i] else est(i,w,max(la,lb)));L=[]
    for k in own.get(i,[]):
        h=PH[k] or (PF[k]*3.3+1 if PF[k] else None)
        if h:L.append((shapely.simplify(P[k],.7),PM[k] or 0,h))
    if L:
        low=[q for q,m,h in L if m<=2.5];L=[(q,0 if m>2.5 and not any(o.contains(q.representative_point()) for o in low) and not any(m2<m<=h2+2 and q2 is not q and q2.contains(q.representative_point()) for q2,m2,h2 in L) else m,h) for q,m,h in L]
    else:L=[(SG[i],0,h0)]
    k=rk(cx[i],cz[i]);ox,oz=ro(k);c=int(ck(cx[i],cz[i]));mxh=0
    if i in KES:
        L2=[]
        for q,m,h in L:
            if m>=4:L2.append((q,m,h));continue
            kc=kes(q,i);ulush=sum(x.area for x in kc)/max(q.area,1)
            if h>9 and ulush>.45:L2+=[(x,m,4.3) for x in kc]+[(q,4.3,h)]
            elif ulush>.4:L2+=[(x,m,h) for x in kc]
        L=L2
    for q,m,h in L:
        for s in polys([q]):
            if s.area<14:continue
            s=shapely.geometry.polygon.orient(s);h=min(float(h),300);mxh=max(mxh,h)
            RG[k]['B'].append([c,round(m*10),round(h*10),255 if (RSH[i] in('dome','onion') or 'horsu bozori' in nm[i]) and h==max(z[2] for z in L) else int(rng.integers(0,255)),dl(s.exterior.coords[:-1],ox,oz)]+[dl(r.coords[:-1],ox,oz) for r in s.interiors if shapely.Polygon(r).area>30]);nB+=1
            if m<2.5:SOL.append(s)
    if mxh>=8.5 or AR[i]>300:
        kf=min(1,(AR[i]/max(1,la*lb))**.5);FAR.append([int((cx[i]-X0)*2),int((cz[i]-Z0)*2),int(la*kf*2),int(lb*kf*2),int(mxh*2),int(np.arctan2(-A[1],A[0])*100)])
print('gumbaz',sum(x=='dome' or x=='onion' for x in RSH),[nm[i] for i in range(len(nm)) if 'hors' in nm[i]][:6]);log('chizildi',nB,'uzoq',len(FAR))
# --- nomlar: tumanlar, metro, vokzallar
i_,ig=rd('infrastructure',['names','class']);ic=i_['class'].to_pylist();inn=nom(i_);PL=[];seen=set()
for n,s_,g in zip(an,ast,ag):
    if s_=='county' and CITY.contains(g.representative_point()):c=g.representative_point();PL.append([n.replace(' Tumani','').replace(' tumani',''),0,int(c.x),int(c.y),[int(round(x)) for x in np.array(shapely.simplify(max(polys([g]),key=lambda q:q.area),25).exterior.coords).ravel()]])
for n,c,g in zip(inn,ic,ig):
    if c in('subway_station','railway_station') and n and n not in seen and ZONE.contains(g.centroid):seen.add(n);PL.append([n,1 if c[0]=='s' else 2,int(g.centroid.x),int(g.centroid.y)])
log('nomlar',len(PL),[p[0] for p in PL if p[1]==0])
# --- yer niqobi
u,ug=rd('land_use',['class']);uc=u['class'].to_pylist();l,lg=rd('land',['class']);lc=l['class'].to_pylist();w_,wg=rd('water',['class']);wc=w_['class'].to_pylist()
GR=('park','garden','grass','village_green','recreation_ground','meadow','flowerbed','golf_course','farmland','orchard','vineyard','allotments','cemetery','pitch','greenhouse_horticulture','farmyard','plant_nursery');LG=('wood','forest','grassland','scrub','grass','wetland','heath')
gr=np.array(polys([g for g,c in zip(ug,uc) if c in GR]+[g for g,c in zip(lg,lc) if c in LG]));pv=np.array(polys([g for g,c in zip(ug,uc) if c in('pedestrian','plaza','playground')]));wp=np.array(polys(wg));wl=np.array([g for g in wg if g.geom_type in('LineString','MultiLineString')]);wlc=[c for g,c in zip(wg,wc) if g.geom_type in('LineString','MultiLineString')]
tgr,tpv,twp,twl=(shapely.STRtree(x) for x in(gr,pv,wp,wl));WWL=dict(river=16,canal=7,stream=2.5,ditch=1.6,drain=1.6)
def mask(bx,S,blur):
    x0,z0,x1,z1=bx;B=shapely.box(x0-20,z0-20,x1+20,z1+20);k=S/(x1-x0);f=lambda c:[((x-x0)*k,(y-z0)*k) for x,y in np.array(c)[:,:2]];out=[]
    for arr,tree,ln in((pv,tpv,None),(gr,tgr,None),(wp,twp,wl)):
        a_=Image.new('L',(S,int(S*(z1-z0)/(x1-x0))),0);d=ImageDraw.Draw(a_)
        for j in sorted(tree.query(B,predicate='intersects')):
            d.polygon(f(arr[j].exterior.coords),255)
            for r in arr[j].interiors:d.polygon(f(r.coords),0)
        if ln is not None:
            for j in twl.query(B,predicate='intersects'):
                g=wl[j]
                for q in(g.geoms if hasattr(g,'geoms') else [g]):d.line(f(q.coords),255,max(1,round(WWL.get(wlc[j],3)*k)))
        out.append(a_.filter(ImageFilter.GaussianBlur(blur)))
    return Image.merge('RGB',out)
# --- daraxtlar
C1=[];
for v,w,c in roads:
    if c>7:continue
    st_,pr=(9.5,.82) if c<=4 else(12,.6) if c<=5 else(17,.55);L=np.r_[0,np.cumsum(np.hypot(*np.diff(v,axis=0).T))]
    for sd in(1,-1):
        s_=np.arange(rng.random()*st_+6,L[-1]-5,st_)
        if not len(s_):continue
        s_=s_[rng.random(len(s_))<pr]+0;j=np.clip(np.searchsorted(L,s_)-1,0,len(v)-2);d=v[j+1]-v[j];n=np.hypot(*d.T)[:,None];d=d/np.maximum(n,1e-6);q=v[j]+d*(s_-L[j])[:,None];o=w/2+(3+1.4 if c<=5 else 1.6)+rng.random(len(s_))*.8;C1.append(np.c_[q[:,0]-d[:,1]*o*sd,q[:,1]+d[:,0]*o*sd])
def scat(ps,dens,cap=9e9):
    o=[]
    for q in ps:
        n=int(min(cap,q.area/dens))
        if n<1:continue
        b=q.bounds;m=int(n*(b[2]-b[0])*(b[3]-b[1])/q.area);
        if m>400000:m=400000
        x=np.c_[b[0]+rng.random(m)*(b[2]-b[0]),b[1]+rng.random(m)*(b[3]-b[1])];o.append(x[shapely.contains_xy(q,x[:,0],x[:,1])])
    return o
sel=lambda A,c,K:polys([g for g,k in zip(A,c) if k in K])
C2=scat(sel(ug,uc,('park','garden','cemetery')),130)+scat(sel(lg,lc,('wood','forest')),75)+scat(sel(ug,uc,('orchard','allotments')),170)+scat(sel(ug,uc,('grass','recreation_ground')),260)+scat(sel(ug,uc,('residential','school','kindergarten','hospital','university','college')),620)
tp=[shapely.get_coordinates(g)[0] for g,c in zip(lg,lc) if c=='tree'];C3=[np.array(tp)]
OLD=np.fromfile('../../xar/d/t.bin','<f4').reshape(-1,3)[:,:2];OY=np.fromfile('../../xar/d/y.bin','<f4').reshape(-1,2);OLD=np.concatenate([OLD,OY[rng.random(len(OY))<.6]])
ob=(-750,1150,-4450,950);old=lambda T:(T[:,0]>ob[0])&(T[:,0]<ob[1])&(T[:,1]>ob[2])&(T[:,1]<ob[3]);T=np.concatenate(C1+C2+C3);T=np.concatenate([OLD[old(OLD)],T[~old(T)]]);T=T[shapely.contains_xy(ZONE,T[:,0],T[:,1])];log('nomzod',len(T))
T=T[(np.hypot(T[:,0]-428,T[:,1]+3821)>60)&~((T[:,0]>198)&(T[:,0]<275)&(T[:,1]>-50)&(T[:,1]<45))]
# siyraklashtirish: 3 m katakda bitta
_,ui=np.unique(np.floor(T/3.2).astype(int),axis=0,return_index=True);T=T[np.sort(ui)]
bad=np.zeros(len(T),bool);pt=shapely.points(T);bad[shapely.STRtree(np.array(SOL)).query(pt,predicate='dwithin',distance=.7)[0]]=1
rl=shapely.STRtree([shapely.LineString(v) for v,w,c in roads]);rw=np.array([w/2+1.2 for v,w,c in roads]);a_,b_=rl.query(pt,predicate='dwithin',distance=17);dd=shapely.distance(pt[a_],rl.geometries[b_]);bad[a_[dd<rw[b_]]]=1;bad[twp.query(pt,predicate='within')[0]]=1;T=T[~bad];log('daraxt',len(T))
for k_ in range(len(T)):
    x,z=T[k_];k=rk(x,z);RG[k]['T'].append((int(ck(x,z)),x,z))
# Chorsu bozori gumbazi (xaritada tom shakli yozilmagan)
kc_=rk(-3700,-1735)
for b in RG[kc_]['B']:
    if b[2]==170 and len(b[4])==50 and abs(ro(kc_)[0]+b[4][0]/10+3686)<4 and abs(ro(kc_)[1]+b[4][1]/10+1735)<4:b[2],b[3]=90,255
# --- yozish
rg={};tot=0;NT=0
for k,o in RG.items():
    if k in rg:continue
    ox,oz=ro(k);f=f'h_{k[0]}_{k[1]}';o['B'].sort(key=lambda b:b[0]);T_=sorted(o['T']);xy=np.round((np.array([t[1:] for t in T_]).reshape(-1,2)-[ox,oz])*5).astype(int);o['T']=np.concatenate([xy[:1],np.diff(xy,axis=0)]).ravel().tolist() if len(xy) else [];rg[f'{k[0]}_{k[1]}']=len(xy);NT+=len(xy)
    s_='{'+',\n'.join('"%s":[%s]'%(q,(',\n' if q!='T' else ',').join(json.dumps(x,separators=(',',':')) for x in o[q])) for q in 'BSFT')+'}';open(OUT+f+'.json','w').write(s_);tot+=len(s_);mask((ox,oz,ox+RS,oz+RS),1280,.7).save(OUT+f+'.jpg',quality=72)
log('hudud',len(rg),'MB',round(tot/1e6,1),'daraxt',NT)
S=2048;mask((X0,Z0,X1,Z1),S,.6).save('../web/yer.jpg',quality=80)
zc=[int(round(x)) for x in np.array(shapely.simplify(max(polys([CITY]),key=lambda q:q.area),12).exterior.coords).ravel()]
s_=json.dumps(dict(bx=[X0,X1,Z0,Z1],ni=NI,nj=NJ,rs=RS,rg=rg,nt=NT,names=list(NM),chegara=zc,PL=PL),separators=(',',':'),ensure_ascii=False)[:-1]+',\n"R":[\n'+',\n'.join(json.dumps(r,separators=(',',':')) for r in R)+'],\n"U":[\n'+',\n'.join(json.dumps(r,separators=(',',':')) for r in FAR)+']}';_c=pq.read_table(D+'infrastructure.parquet',columns=['class'])['class'].to_pylist();_g=rd('infrastructure')[1]
SV=[int(round(v)) for g,c in zip(_g,_c) if c=='traffic_signals' for v in shapely.get_coordinates(g)[0]]
s_=s_[:-1]+',\n"SV":'+json.dumps(SV,separators=(',',':'))+'}'
open('../web/shahar.json','w').write(s_);log('shahar.json MB',round(len(s_)/1e6,1))
