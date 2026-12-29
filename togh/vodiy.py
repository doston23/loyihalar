# Tog' vodiysi (960x1920): protsedural Blender sahnasi. python vodiy.py CHIQISH.exr [samples] [scale%]   yoki   CHIQISH.blend
# video kadrlari: python vodiy.py PAPKA/ samples scale% solid|render|harakat BOSH OXIRI QADAM
# harakat = shamol/suv xaritasi: R egilish (m), G titrash (m), B suv
import sys; from umumiy import *
OUT = sys.argv[1]; SPP = int(sys.argv[2]) if len(sys.argv) > 2 else 48; SCALE = int(sys.argv[3]) if len(sys.argv) > 3 else 100
MODE = sys.argv[4] if len(sys.argv) > 4 else 'render'; MASK = MODE == 'harakat'; SOLID = MODE == 'solid' or MASK
W, H, F, HOR = 960, 1920, 1400., 820.
rng = np.random.default_rng(3); ip = lambda x, k: np.interp(x, [a for a, _ in k], [b for _, b in k])
def P(u, v, y): return np.stack([(u-W/2)/F*y, y, (HOR-v)/F*y], -1)

# ---------- materiallar ----------
def M_ground():
    s = N('yer'); a = s.noise(.22, 8); b = s.noise(3, 8); L = s.n('CameraData').outputs['View Distance']
    c = s.mix(s.ss(a, .38, .62), (.09, .135, .018), (.23, .22, .045)); c = s.mix(s.ma('MULTIPLY', s.ss(b, .45, .7), .5), c, (.06, .09, .015))
    st = s.ss(s.noise(.5, 10, rough=.7), .60, .66); c = s.mix(s.ma('MULTIPLY', st, s.ss(L, 70, 130)), c, (.30, .28, .24))
    c = s.mix(s.ss(s.ma('ADD', s.attr('shag'), s.ma('MULTIPLY', s.ma('SUBTRACT', s.noise(.9, 9), .5), .9)), .42, .56), c, s.mix(s.ss(s.noise(1.7, 9, rough=.7), .4, .62), (.10, .10, .095), (.33, .32, .31)))
    w = s.ss(s.attr('suv'), .45, .55); f = s.ss(s.noise(1.1, 9, 1.2, rough=.68), .44, .62)
    c = s.mix(w, c, s.mix(f, (.12, .16, .19), (.62, .66, .72)))
    ro = s.ma('SUBTRACT', .95, s.ma('MULTIPLY', w, .7)); return s.done(c, ro, s.bump(s.ma('ADD', a, b), .7, .15))
def M_far(near):
    s = N('tog%d' % near); k = 5. if near else 1.; fine = s.noise(.03*k, 11, .4, rough=.7); med = s.noise(.008*k, 9, .5); mp = s.n('Mapping', {'Vector': s.pos(), 'Scale': (.02*k, .02*k, .004*k), 'Rotation': (0, .35 if near else .1, 0)}).outputs[0]; cr = s.noise(1., 9, .6, mp, .68)
    c = s.mix(s.ss(fine, .36, .66), (.045, .05, .055), (.27, .26, .25) if near else (.23, .23, .235)); c = s.mix(s.ma('MULTIPLY', s.ss(cr, .48, .62), .6), c, (.03, .033, .04))
    g = s.ss(s.ma('ADD', s.attr('yashil'), s.ma('MULTIPLY', s.ma('SUBTRACT', fine, .5), 1.5)), .42, .6)
    c = s.mix(g, c, s.mix(s.ss(med, .4, .62), (.028, .055, .014), (.10, .13, .035)))
    t = s.ss(s.ma('ADD', s.attr('shag'), s.ma('MULTIPLY', s.ma('SUBTRACT', cr, .5), 1.)), .42, .6); c = s.mix(t, c, s.mix(s.ss(s.noise(.12*k, 9, rough=.75), .4, .6), (.17, .165, .16), (.36, .35, .34)))
    sn = s.ss(s.ma('ADD', s.attr('qor'), s.ma('MULTIPLY', s.ma('SUBTRACT', cr, .5), 1.1)), .5, .57); c = s.mix(sn, c, (.62, .66, .72))
    return s.done(c, .9, s.bump(s.ma('ADD', fine, cr), .9, 14./k))
def fol(n, a, b, tr=.35, r=.5):
    s = N(n); return s.done(s.mix(s.rnd(), a, b), r, None, tr)
def M_stone(n, a, b, moss):
    s = N(n); x = s.noise(3, 10, .5, rough=.65); y = s.noise(11, 9, rough=.7); c = s.mix(s.ss(x, .38, .62), a, b); c = s.mix(s.ma('MULTIPLY', s.ss(y, .5, .64), moss), c, (.035, .035, .03)); return s.done(c, .85, s.bump(s.ma('ADD', x, y), .9, .06))
yer, togU, togN = M_ground(), M_far(0), M_far(1)
pine = fol('archa', (.07, .16, .02), (.18, .27, .04)); pinefar = fol('archa_uzoq', (.03, .06, .018), (.055, .10, .028)); larch = fol('tilogoch', (.08, .20, .02), (.14, .29, .035), .5); larchd = fol('tilogoch2', (.045, .13, .018), (.08, .19, .025))
bark = N('postloq').done((.05, .038, .03))
gA = fol('ot', (.14, .25, .012), (.30, .36, .03), .5); gB = fol('ot2', (.34, .33, .07), (.26, .27, .05), .5); yel = fol('sariq', (.85, .62, .01), (.95, .75, .03), .3); red = fol('qizil', (.38, .06, .03), (.50, .13, .05), .3); stem = fol('poya', (.08, .16, .015), (.13, .22, .02), .4)
bm = {k: fol('buta_'+k, a, b, .35, r) for k, a, b, r in (('q', (.04, .095, .014), (.09, .17, .025), .5), ('o', (.07, .15, .016), (.15, .25, .03), .5), ('k', (.09, .125, .06), (.17, .21, .11), .5), ('g', (.03, .08, .014), (.065, .14, .025), .35))}

if SOLID:
    wh = solidmat('oq', (.56, .56, .56)); yer = togU = togN = wh; pine, pinefar, larch, larchd = [solidmat('s%d' % i, c, .75) for i, c in enumerate([(.085, .14, .035), (.08, .13, .04), (.10, .19, .035), (.055, .11, .025)])]
    bark = solidmat('sb', (.10, .055, .045), .7); gA, gB, stem = solidmat('sg', (.30, .38, .06), .8), solidmat('sg2', (.48, .44, .2), .8), solidmat('sg3', (.2, .3, .05), .8); yel, red = solidmat('sy', (.75, .55, .03), .9), solidmat('sr', (.42, .06, .02), .9)
    bm = {k: solidmat('sbm'+k, c, .75) for k, c in (('q', (.06, .11, .025)), ('o', (.10, .17, .035)), ('k', (.11, .14, .09)), ('g', (.05, .10, .025)))}
def M_move(name, kind):      # harakat xaritasi materiallari
    s = N(name); R = G_ = B_ = 0.
    if kind == 'suv': B_ = s.ss(s.attr('suv'), .45, .55)
    if kind == 'archa':       # egilish balandlik^2, titrash shox uzunligi bo'yicha
        i = s.n('ObjectInfo'); d = s.n('SeparateXYZ', {0: s.n('VectorMath', {0: s.pos(), 1: i.outputs['Location']}, operation='SUBTRACT').outputs[0]}).outputs; z = s.n('SeparateXYZ', {0: s.n('TexCoord').outputs['Object']}).outputs[2]
        R = s.ma('MULTIPLY', s.ma('MULTIPLY', d[2], z), .035); G_ = s.ma('MULTIPLY', s.ma('SQRT', s.ma('ADD', s.ma('MULTIPLY', d[0], d[0]), s.ma('MULTIPLY', d[1], d[1]))), .05)
    if kind == 'ot':          # buta barglari: obyekt rangi (balandlik, barg, 0, alfa 0); maysa: tubidan balandlik
        i = s.n('ObjectInfo'); c = s.n('SeparateColor', {0: i.outputs['Color']}).outputs; al = i.outputs['Alpha']; h = s.n('SeparateXYZ', {0: s.n('VectorMath', {0: s.pos(), 1: i.outputs['Location']}, operation='SUBTRACT').outputs[0]}).outputs[2]
        inv = s.ma('SUBTRACT', 1., al); R = s.ma('ADD', s.ma('MULTIPLY', s.ma('MULTIPLY', h, .28), al), s.ma('MULTIPLY', s.ma('MULTIPLY', c[0], .07), inv)); G_ = s.ma('MULTIPLY', s.ma('MULTIPLY', c[1], .22), inv)
    q = s.n('CombineColor'); [s.t.links.new(v, q.inputs[k]) for k, v in enumerate((R, G_, B_)) if v != 0.]
    if R == 0.: q.inputs[0].default_value = 0
    s.t.links.new(s.n('Emission', {'Color': q.outputs[0]}).outputs[0], s.out.inputs[0]); return s.m
if MASK:
    yer = M_move('h_suv', 'suv'); togU = togN = M_move('h_nol', ''); pine = pinefar = larch = larchd = bark = M_move('h_archa', 'archa'); gA = gB = stem = yel = red = M_move('h_ot', 'ot'); bm = {k: gA for k in bm}
# ---------- ekran fazosidagi qatlamlar ----------
class Sheet: pass
def sheet(name, uv, nu, nv, sil, bot, depth, mat, attrs, pw=1., jag=0., js=0):
    u = np.linspace(*uv, nu); t = sil(u)+(jag*(fbm(u, 0*u, 0, .035, 5, js, True)-.45) if jag else 0); q = np.linspace(0, 1, nv)[:, None]**pw
    V = t+(bot-t)*q; U = np.broadcast_to(u, V.shape).copy(); Y = depth(U, V, V-t); p = P(U, V, Y); a = attrs(U, V, V-t)
    grid(name, p[..., 0], p[..., 1], p[..., 2], mat, a); s = Sheet(); s.U, s.V, s.p, s.a = U, V, p, a; s.w = np.gradient(V, axis=0).clip(0); return s
def pick(s, dens, n):
    w = (s.w*dens(s.U, s.V)).ravel(); i = rng.choice(w.size, n, p=w/w.sum()); return s.p.reshape(-1, 3)[i], s.U.ravel()[i], s.V.ravel()[i]
def relief(U, V, uc, seed, sc):       # cho'qqidan tushuvchi qobirg'alar
    a, b = fbm(U, V, 0, .010*sc, 4, seed)*36/sc, fbm(U, V, 0, .010*sc, 4, seed+1)*30/sc; x = U-uc
    return fbm(x+a, V*.17+b, 0, .0095*sc, 3, seed+2, True)+.45*fbm(x+a, V*.26+b, 0, .031*sc, 4, seed+3, True)+.14*fbm(U+a, V*.8, 0, .10*sc, 4, seed+4, True)

# uzoq chap/markaziy tog' tizmasi
sB = [(-60,470),(0,452),(20,446),(45,448),(75,466),(100,468),(122,440),(135,430),(152,434),(180,456),(208,450),(225,440),(240,434),(256,455),(275,482),(300,512),(335,542),(368,536),(385,526),(400,522),(425,540),(445,560),(462,566),(478,552),(490,546),(510,574),(545,588),(580,580),(605,584),(640,606),(665,612),(700,600),(735,588),(762,580),(785,586),(800,578),(830,606),(900,640)]
greenline = lambda u: ip(u, [(-60,590),(0,618),(60,645),(120,690),(200,735),(300,770),(370,770),(450,790),(560,790),(640,770),(800,720)])
def dB(U, V, d):
    q = np.clip(d/(950-(V-d)), 0, 1); far = ip(U, [(0, 3300), (300, 3900), (600, 7500), (900, 7500)]); near = ip(U, [(-60, 520), (200, 760), (430, 1300), (620, 1900), (900, 2200)])
    y = np.exp(np.log(far)*(1-q**.8)+np.log(near)*q**.8); r = relief(U+(V-450)*.25*np.tanh((330-U)/160), V, 300, 11, 1.); e = (1-.6*sst(610, 720, V))*sst(0, 45, d)*(1-.72*sst(-40, 90, V-greenline(U)))
    return y*(1-(r-.95)*.19*e)
def aB(U, V, d):
    n = fbm(U, V, 0, .02, 5, 71); g = V-greenline(U)
    gr = np.exp(-((U-ip(V, [(560, 20), (640, 175), (720, 250), (800, 330)]))/55)**2)*sst(560, 640, V)+np.exp(-((U-ip(V, [(600, 400), (700, 440), (800, 480)]))/90)**2)*sst(640, 700, V)*sst(850, 760, V)+sst(540, 650, U)*sst(655, 700, V)
    wu, wv = U+fbm(U, V, 0, .035, 4, 91)*26, V+fbm(U, V, 0, .035, 4, 92)*26; wn = np.clip(.75+1.5*fbm(U, V, 0, .06, 4, 93), .1, 2)
    line = lambda pts, w: np.exp(-(np.min([np.hypot(wu-a, wv-b) for a, b in zip(np.interp(np.linspace(0, 1, 60), np.linspace(0, 1, len(pts)), [p[0] for p in pts]), np.interp(np.linspace(0, 1, 60), np.linspace(0, 1, len(pts)), [p[1] for p in pts]))], axis=0)/(w*wn*1.25))**2)
    snow = np.maximum.reduce([line([(362, 682), (420, 700), (505, 726)], 5), line([(395, 640), (408, 660), (430, 690)], 7), line([(428, 622), (438, 640)], 6), line([(535, 700), (560, 688)], 7), line([(612, 670), (625, 655), (648, 640)], 8), line([(620, 690), (660, 702)], 6), line([(712, 628), (748, 625)], 9), line([(0, 575), (60, 585)], 7), line([(60, 470), (66, 500)], 5), line([(180, 545), (195, 500)], 3), line([(585, 640), (600, 610)], 4), line([(215, 605), (260, 612)], 4)])
    return {'yashil': 1.1*sst(-25, 30, g+n*60)-.75*np.clip(gr, 0, 1)*sst(80, 10, g), 'shag': .95*np.clip(gr, 0, 1)*sst(150, 40, g)+.6*line([(300, 775), (370, 830), (440, 860)], 6)+.7*line([(560, 790), (490, 850), (430, 915)], 7), 'qor': snow}
B = sheet('uzoq_tog', (-60, 900), 1700, 1000, lambda u: ip(u, sB), 960, dB, togU, aB, jag=9, js=5)
# o'ng tog'
sC = [(400,962),(430,944),(470,896),(500,874),(530,856),(570,815),(600,790),(640,760),(680,724),(715,702),(740,680),(770,640),(800,612),(830,575),(850,550),(870,535),(900,514),(930,498),(960,490),(1020,470)]
def dC(U, V, d):
    q = np.clip(d/330, 0, 1.3); y = ip(U, [(400, 760), (700, 700), (1020, 560)])*(1-.36*q); r = relief(U+V*.55, V, 700, 31, 1.15); return y*(1-(r-.95)*.13*sst(0, 40, d))
def aC(U, V, d):
    n = fbm(U, V, 0, .016, 5, 72); scree = sst(0, 14, V-ip(U, [(640, 935), (700, 905), (760, 868), (826, 832)]))*sst(0, 10, ip(U, [(640, 958), (700, 948), (760, 925), (830, 880)])-V)*sst(640, 660, U)*sst(836, 822, U)
    cliff = np.exp(-((U-910)/75)**2-((V-825-(U-910)*-.35)/38)**2); return {'yashil': .80+.9*n-1.*cliff-.25*sst(40, 0, d)+.35*sst(880, 960, V), 'shag': 1.2*scree, 'qor': 0*U-1}
C = sheet('ong_tog', (400, 1020), 1250, 1100, lambda u: ip(u, sC), 1030, dC, togN, aC, jag=9, js=8)
# yer: oldingi o'tloqdan daryo vodiysigacha bitta sirt
top = lambda u: ip(u, [(-80,790),(0,808),(60,835),(130,868),(200,895),(330,938),(440,968),(560,985),(660,975),(800,960),(1040,950)])+6*fbm(u, 0*u, 0, .03, 4, 3)
kY = [(790,450),(880,360),(930,285),(1000,195),(1080,125),(1150,92),(1235,62),(1300,38),(1400,20),(1500,13),(1700,6.6),(1850,4.4),(1990,3.3)]
river = [(880,1030,6),(845,1045,9),(805,1068,15),(775,1088,18),(735,1102,14),(690,1112,12),(640,1130,9),(590,1152,8),(540,1176,12),(505,1192,17),(460,1212,24),(425,1238,26),(350,1275,18),(270,1300,14),(200,1290,10)]
rt = np.linspace(0, len(river)-1, 160); ru, rv, rw = [np.interp(rt, range(len(river)), [r[k] for r in river]) for k in range(3)]
def rdist(U, V):
    o = np.full(U.shape, 9.); m = (V > 1000) & (V < 1350); a = np.full(m.sum(), 9.)
    for x, y, w in zip(ru, rv, rw): a = np.minimum(a, np.hypot((U[m]-x)*.55, V[m]-y)/w)
    o[m] = a; return o
def gy(U, V):
    v = V+ip(U, [(0, -22), (480, 0), (960, 14)])*sst(1230, 1420, V); y = np.exp(np.interp(v, [a for a, _ in kY], np.log([b for _, b in kY])))
    return y*(1+.05*fbm(U, V*2.2, 0, .008, 4, 14)*sst(1000, 1300, V)+.10*fbm(U, V*2, 0, .012, 4, 15)*sst(1250, 1050, V)+.012*fbm(U, V*2.5, 0, .05, 4, 16))
def aG(U, V, d):
    r = rdist(U, V); path = np.exp(-((V-ip(U, [(180, 1140), (230, 1190), (260, 1215)]))/14)**2)*sst(175, 190, U)*sst(275, 255, U)
    return {'suv': sst(1.25, .8, r+.35*fbm(U, V, 0, .06, 4, 18)), 'shag': np.maximum(1.0*sst(2.5, 1.2, r), .75*path)}
G = sheet('yer', (-80, 1040), 1100, 1300, top, 1985, lambda U, V, d: gy(U, V), yer, aG)
def at(u, v): u, v = np.atleast_1d(float(u)), np.atleast_1d(float(v)); return P(u, v, gy(u, v))[0]

# ---------- daraxtlar ----------
def conifer(name, seed, mats, lean, lev, br, tw, nl, L0, W0, droop=.0, bare=.06):
    g = np.random.default_rng(seed); parts = [(*tube([(0, 0, 0), (.004, 0, .5), (0, 0, 1)], [.016, .010, .001], 7), 1)]; Bp, D, U, L = [], [], [], []
    for z in np.linspace(bare, .985, lev):
        for a in g.uniform(0, 2*np.pi, br):
            l = (lean*(1-z)**.75*g.uniform(.55, 1.15)*(.55+.45*sst(bare, .22, z)))+.012; d = np.array([math.cos(a), math.sin(a), droop*(1-z)+.30*z+g.uniform(-.1, .1)]); d /= np.linalg.norm(d); s = np.array([-math.sin(a), math.cos(a), 0]); q = np.linspace(.1, 1, max(3, int(tw*(l/lean)**.5)))
            c = np.array([0, 0, z])+d*(l*q)[:, None]+np.array([0, 0, 1])*(.10*l*q**2)[:, None]
            if l > .05 and tw > 9: parts.append((*tube(np.array([[0, 0, z], [0, 0, z]+d*l*.5, c[-1]]), [.004, .0025, .0008], 3), 1))
            k = np.repeat(c, nl, 0); sg = g.choice([-1, 1], len(k))[:, None]; dd = d*.6+s*sg*g.uniform(.3, 1, (len(k), 1))+g.normal(0, .35, (len(k), 3)); Bp.append(k+g.normal(0, .004, k.shape)); D.append(unit(dd)); L.append(L0*g.uniform(.6, 1.2, len(k))*(1.1-.5*z))
    Bp, D, L = np.concatenate(Bp), np.concatenate(D), np.concatenate(L); up = unit(g.normal(size=D.shape)+[0, 0, 1.2]); parts.append((*leafquads(Bp, D, up, L, np.full(len(L), W0)), 0)); v, f, i = join(parts); return mesh(name, v, f, mats, False, None, i)
mid = [conifer('m%d' % i, i, [pine, bark], .25+.05*(i % 3), 26, 8, 7, 3, .055, .0075) for i in range(6)]
far = [conifer('f%d' % i, 20+i, [pinefar, bark], .20, 14, 6, 5, 2, .08, .016) for i in range(4)]
big = [conifer('b0', 41, [larch, bark], .31, 46, 8, 20, 8, .030, .0016, -.10), conifer('b1', 42, [larchd, bark], .24, 60, 9, 18, 9, .032, .0019, -.15)]
def plant(p, px, ms):
    for q, h in zip(p, px): obj(ms[rng.integers(len(ms))], q-[0, 0, .02*h/F*q[1]], (rng.normal(0, .03), rng.normal(0, .03), rng.uniform(0, 6.28)), h/F*q[1])
nz = lambda U, V, f, s: fbm(U, V*1.6, 0, f, 4, s)
def dLeft(U, V):
    lo = ip(U, [(0, 1150), (140, 1165), (190, 1120), (260, 1080), (330, 1010), (520, 1010), (640, 1010)]); n = nz(U, V, .02, 51); return (sst(8, -30, V-lo)*(n > -.12+.25*sst(870, 1000, V)*sst(60, 200, U))+.10*(V < 1110)*(n > .02))*(U < 640)*(rdist(U, V) > 2.2)
p, u, v = pick(G, dLeft, 1250); plant(p, ip(v, [(800, 20), (900, 27), (1000, 36), (1150, 54)])*rng.uniform(.6, 1.35, len(v)), mid)
p, u, v = pick(G, lambda U, V: (U > 560)*(V < 1055)*(1-(U > 650)*(U < 850)*(V < 1000))*(nz(U, V, .025, 52) > -.12+.4*sst(720, 600, U))*(rdist(U, V) > 1.7), 420); plant(p, rng.uniform(22, 50, len(v)), mid)
p, u, v = pick(C, lambda U, V: sst(ip(1.*V, [(860, 90), (960, -10)]), 0, 0*V+1)*0+(V > ip(U, [(430, 940), (640, 950), (760, 948), (850, 905), (1000, 890)]))*(V < 1010)*(C.a['shag'] < .1)*1., 900); plant(p, rng.uniform(13, 32, len(v)), mid)
p, u, v = pick(C, lambda U, V: (nz(U, V, .03, 53) > .16)*(V > 640)*(V < 930)*(C.a['shag'] < .1), 260); plant(p, rng.uniform(5, 12, len(v)), far)
p, u, v = pick(B, lambda U, V: sst(0, 45, V-ip(U, [(-60, 700), (0, 725), (100, 775), (200, 800), (300, 850), (400, 905), (450, 950)]))*(U < 440)+.35*(V > greenline(U)+15)*(nz(U, V, .022, 54) > .14)*(U < 480), 7500); plant(p, ip(u, [(0, 13), (200, 10), (450, 7)])*rng.uniform(.7, 1.3, len(v)), far)
plant([at(318, 1424)], [372], big[:1]); plant([at(868, 1300), at(944, 1290), at(1000, 1270)], [250, 345, 300], big[1:]); plant([at(905, 1240), at(820, 1080)], [110, 60], mid)

# ---------- butalar ----------
def ros(n, m, k, L, Wd, seed):
    g = np.random.default_rng(seed); a = np.arange(k)*2.4; el = np.linspace(-.3, 1.1, k); d = np.stack([np.cos(a)*np.cos(el), np.sin(a)*np.cos(el), np.sin(el)], 1)+g.normal(0, .15, (k, 3)); return mesh(n, *leafquads(d*.1, unit(d), np.tile([0, 0, 1.], (k, 1)), L*g.uniform(.7, 1.15, k), np.full(k, Wd)), m, False)
RS = {k: [ros('r'+k+str(i), m, 13, 1., .30 if k != 'k' else .17, i) for i in range(4)] for k, m in bm.items()}; RS['g'] = [ros('rg%d' % i, bm['g'], 11, 1., .21, i) for i in range(4)]
YF = [ros('yf%d' % i, yel, 12, 1., .34, 60+i) for i in range(3)]
def inst(o, d, tilt=.35, c=None):
    if c: o.color = (*c, 0, 0)
    o.rotation_euler = Vector(d+rng.normal(0, tilt, 3)).to_track_quat('Z', 'Y').to_euler()
def bush(u, vb, rx, ry, k, leaf, fl=0., dens=1.):
    b = at(u, vb); s = b[1]/F; nb = 18; g = rng; c = np.stack([(np.linspace(-.74, .74, nb)+g.uniform(-.08, .08, nb))*rx, g.uniform(-.5, .5, nb)*rx, np.where(np.arange(nb) % 2, g.uniform(.75, 1.2, nb), g.uniform(.2, .6, nb))*ry], 1); c[:, 2] *= 1-.55*(np.abs(c[:, 0])/rx)**1.5; r = g.uniform(.38, .58, nb)*min(rx, ry*.8); leaf *= .74; ry *= 1.9; n = int(dens*5.5*(rx*ry)/leaf**2)+80
    j = g.integers(0, nb, n); d = unit(g.normal(size=(n, 3))); q = c[j]+d*(r[j]*g.random(n)**.28*(1+.35*(g.random(n) < .12)))[:, None]; q[:, 2] = np.abs(q[:, 2])
    for x, e in zip(q, d): inst(obj(RS[k][g.integers(4)], b+x*s, (0, 0, 0), leaf*s*g.uniform(.7, 1.25)), e+np.array([0, 0, .4]), c=(x[2]*s, leaf*s))
    if fl:
        T = q[(q[:, 2] > ry*.62) & (d[:, 2] > .15)]; T = T[g.random(len(T)) < fl*1.2]
        for x in T: inst(obj(YF[g.integers(3)], b+(x+[0, 0, leaf*.9])*s, (0, 0, 0), leaf*s*g.uniform(.35, .6)), np.array([0, -.3, 1.]), c=(x[2]*s, leaf*s))
for a in [(532,1300,60,46,'q',7),(580,1240,40,34,'q',6),(612,1200,26,24,'q',5),(480,1142,18,16,'q',5),(522,1155,24,18,'q',5),(574,1158,30,24,'q',5),(690,1180,55,28,'q',6),(715,1142,42,22,'q',5),(650,1185,32,24,'k',5),(745,1165,30,16,'q',5),
          (728,1355,82,56,'o',8),(800,1345,50,32,'q',8),(885,1360,46,40,'k',7),(935,1305,55,50,'o',8),(850,1130,40,30,'q',6),(905,1150,60,40,'q',7),(955,1200,50,50,'q',7),(725,1422,42,28,'q',8),(655,1386,20,16,'q',6),(458,1486,36,24,'o',8),(175,1540,20,14,'q',7),(270,1480,24,14,'o',7),
          (40,1210,52,42,'q',8),(110,1235,30,24,'q',7),(155,1410,100,118,'o',8),(45,1565,130,150,'k',9),(185,1495,85,62,'q',8),(255,1440,50,34,'q',8),(385,1400,24,14,'q',7),(120,1525,60,40,'q',8)]: bush(*a)
for u, v in zip(*[x.ravel() for x in (rng.uniform(190, 960, 260), rng.uniform(985, 1235, 260))]):
    rd = rdist(np.array([u]), np.array([v]))[0]; z_ = nz(np.array([u]), np.array([v]), .02, 58)[0]
    if rd > 1.7 and (z_ > -.02 or u > 620 or rd < 3): k_ = rng.uniform(.5, 1.3)*np.interp(v, [985, 1235], [11, 24]); bush(u, v, k_, k_*.5, rng.choice(['q', 'q', 'o', 'k']), 4.5)
bush(620, 1575, 76, 50, 'q', 9, .35); bush(722, 1485, 40, 24, 'o', 8, .25); bush(430, 1690, 145, 98, 'q', 11, .35); bush(50, 1795, 100, 88, 'k', 11); bush(890, 1500, 40, 26, 'k', 9)
bush(775, 1868, 215, 128, 'g', 30, .10, 1.5); bush(925, 1770, 95, 100, 'g', 24, .10, 1.4); bush(630, 1790, 75, 85, 'g', 22, .22); bush(140, 1905, 80, 26, 'o', 13, .8)

# ---------- toshlar ----------
def stone(n, seed, m, sub=3, cuts=12):
    import bmesh
    b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=sub, radius=1); t = bpy.data.meshes.new('t'); b.to_mesh(t); b.free(); v = np.empty(len(t.vertices)*3); t.vertices.foreach_get('co', v); v = v.reshape(-1, 3); f = np.empty(len(t.polygons)*3, np.int32); t.polygons.foreach_get('vertices', f); g = np.random.default_rng(seed)
    for _ in range(cuts): k = unit(g.normal(size=3)); v = v-np.outer(np.maximum(v@k-g.uniform(.6, .9), 0)*.95, k)
    v *= (1+.14*fbm(v[:, 0], v[:, 1], v[:, 2], 1.3, 4, seed)+.05*fbm(v[:, 0], v[:, 1], v[:, 2], 4., 5, seed+1, True))[:, None]; return mesh(n, v, f.reshape(-1, 3), m)
sd = sl = solidmat('tosh', (.66, .66, .66)) if SOLID else 0
if MASK: sd = sl = togU
if not SOLID: sd = M_stone('tosh_qora', (.045, .04, .035), (.15, .135, .12), .8); sl = M_stone('tosh_oq', (.24, .23, .21), (.55, .53, .50), .35)
def big_stone(u, v, w, h, m, seed, rot=0.):
    b = at(u, v); s = b[1]/F; o = obj(stone('xarsang', seed, m, 6), b+np.array([0, 0, h*.30*s]), (0, 0, rot), (w/2*1.12*s, w/2*.8*s, h/2*1.45*s)); return o
big_stone(565, 1412, 136, 56, sd, 4); big_stone(306, 1506, 112, 44, sl, 6, .4); big_stone(828, 1148, 30, 16, sl, 7); big_stone(655, 1268, 36, 12, sl, 9); big_stone(470, 1300, 34, 14, sl, 10)
ss_ = [stone('s%d' % i, 30+i, sl) for i in range(5)]
p, u, v = pick(G, lambda U, V: ((rdist(U, V) > .8) & (rdist(U, V) < 2.1))*1., 1700)
for q in p: obj(ss_[rng.integers(5)], q, tuple(rng.uniform(0, 6, 3)), rng.uniform(1., 4.2)*rng.choice([1, 1, 1.7])/F*q[1])
p, u, v = pick(G, lambda U, V: (V < 1200)*(nz(U, V, .03, 57) > .0)*(U < 640)*1., 420)
for q in p: obj(ss_[rng.integers(5)], q, tuple(rng.uniform(0, 6, 3)), rng.uniform(1.2, 4.)/F*q[1])

# ---------- o't va gullar ----------
def patch(n, seed, cnt, h, fl=None, r=.5, hw=.007):
    g = np.random.default_rng(seed); a = g.uniform(0, 6.28, cnt); q = r*np.sqrt(g.random(cnt)); p = np.stack([q*np.cos(a), q*np.sin(a), 0*q], 1); b = g.uniform(0, 6.28, cnt); hh = g.uniform(*h, cnt); ln = g.uniform(.05, .5, cnt)*hh; d = np.stack([np.cos(b)*ln, np.sin(b)*ln, 0*b], 1); s = np.stack([-np.sin(b), np.cos(b), 0*b], 1)*hw
    m = p+d*.4+np.stack([0*b, 0*b, hh*.6], 1); t = p+d+np.stack([0*b, 0*b, hh], 1)
    if fl is None: v = np.stack([p-s, p+s, m+s*.7, m-s*.7, t], 1).reshape(-1, 3); i = np.arange(cnt)[:, None]*5; return mesh(n, v, np.concatenate([i+[0, 1, 2], i+[0, 2, 3], i+[3, 2, 4]]), [gA, gB], False, None, np.tile(g.random(cnt) < .25, 3))
    v = [np.stack([p-s*.5, p+s*.5, t+s*.4, t-s*.4], 1).reshape(-1, 3)]; f = [np.arange(cnt*4).reshape(-1, 4)]; mi = [np.zeros(cnt)]; o = cnt*4
    for k in range(3):
        c = t+g.normal(0, .010, t.shape); x = unit(g.normal(size=t.shape)+[0, 0, .1]); y = unit(np.cross(x, g.normal(size=t.shape)*.6+[0, -.5, 1])); z = g.uniform(.004, .009, cnt)[:, None]; v.append(np.stack([c-x*z, c-y*z, c+x*z, c+y*z], 1).reshape(-1, 3)); f.append(np.arange(cnt*4).reshape(-1, 4)+o); mi.append(np.ones(cnt)); o += cnt*4
    return mesh(n, np.concatenate(v), np.concatenate(f), [stem, fl], False, None, np.concatenate(mi))
gp = [patch('ot%d' % i, i, 420, (.08, .30)) for i in range(6)]; fy = [patch('gy%d' % i, 10+i, 75, (.18, .36), yel) for i in range(4)]; fr = [patch('gr%d' % i, 20+i, 60, (.16, .34), red) for i in range(2)]
sc_ = lambda y: np.clip(.30+.036*y, 0, 2.6)
def strew(ms, n, dens, k=1.):
    p, u, v = pick(G, lambda U, V: dens(U, V)*(V > 1190)*(rdist(U, V) > 1.8)/(sc_(gy(U, V))/gy(U, V))**2/3000, n)
    for q in p: obj(ms[rng.integers(len(ms))], q-[0, 0, .01], (rng.normal(0, .06), rng.normal(0, .06), rng.uniform(0, 6.28)), k*sc_(q[1])*rng.uniform(.75, 1.25))
strew(gp, 17000, lambda U, V: sst(1170, 1290, V))
strew(fy, 3700, lambda U, V: np.clip(.25+2.2*nz(U, V, .016, 81), .02, 1.4)*sst(1180, 1330, V)*(1-.75*np.exp(-((U-330)/200)**2-((V-1860)/70)**2)))
strew(fr, 420, lambda U, V: np.exp(-((U-150)/130)**2-((V-1760)/75)**2)+.05)

# ---------- yorug'lik, kamera ----------
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (.50, .70, 1, 1); bg.inputs[1].default_value = .55
w.mist_settings.start = 0; w.mist_settings.depth = 6000; w.mist_settings.falloff = 'LINEAR'
l = bpy.data.lights.new('quyosh', 'SUN'); l.energy = 5.2; l.angle = .01; l.color = (1, .94, .82); o = bpy.data.objects.new('quyosh', l); sc.collection.objects.link(o); o.rotation_euler = Vector((.42, -.22, .92)).to_track_quat('Z', 'Y').to_euler()
cam = bpy.data.cameras.new('kamera'); cam.sensor_fit = 'VERTICAL'; cam.sensor_height = 36; cam.lens = F*36/H; cam.shift_y = -(H/2-HOR)/H; cam.clip_end = 30000; cam.clip_start = .2
co = bpy.data.objects.new('kamera', cam); co.rotation_euler = (math.pi/2, 0, 0); sc.collection.objects.link(co); sc.camera = co
r = sc.render; r.engine = 'CYCLES'; r.resolution_x, r.resolution_y, r.resolution_percentage = W, H, SCALE; r.film_transparent = True; c = sc.cycles; c.device = 'CPU'; c.samples = SPP; c.adaptive_threshold = .02
c.max_bounces = 4; c.diffuse_bounces = 3; c.glossy_bounces = 1; c.transmission_bounces = 2; c.use_denoising = c.use_adaptive_sampling = not SOLID; c.sample_clamp_indirect = 4; c.caustics_reflective = c.caustics_refractive = False
sc.view_settings.view_transform = 'Standard'; vl = sc.view_layers[0]; vl.use_pass_mist = vl.use_pass_z = True
print('obyektlar', len(bpy.data.objects))
if OUT.endswith('.blend'): r.film_transparent = False; bpy.ops.wm.save_as_mainfile(filepath=OUT, compress=True); sys.exit()
r.image_settings.media_type = 'MULTI_LAYER_IMAGE'; r.image_settings.file_format = 'OPEN_EXR_MULTILAYER'; r.image_settings.color_depth = '16'; r.filepath = OUT
if not OUT.endswith('/'): bpy.ops.render.render(write_still=True); sys.exit()
for i in range(0, 260):      # sekin oldinga yurish (0.8 m) + 40 px pastga siljish
    co.location[1] = .8*i/250; cam.shift_y = -(H/2-HOR+40*i/250)/H; co.keyframe_insert('location', frame=i); cam.keyframe_insert('shift_y', frame=i)
sc.frame_start, sc.frame_end, sc.frame_step = [int(x) for x in sys.argv[5:8]]; r.use_persistent_data = True; r.filepath = OUT+'####'; bpy.ops.render.render(animation=True)
