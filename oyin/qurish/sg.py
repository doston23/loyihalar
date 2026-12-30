s=open('sport.py').read();i=s.index("cat=lambda");j=s.index("y0=min(")
t=s[:i].replace("if wh:W","if wh and 'BrakePad' in nm:continue\n    if wh:W")
t+=s[i:s.index("P,N,C=cat(B)")]+"f=lambda a:np.stack([a[...,0],a[...,2],-a[...,1]],-1)\np,n,c=cat(W['WheelRearL']);p,n=f(p),f(n);a=p.reshape(-1,3);ce=(a.min(0)+a.max(0))/2;print('G',np.ptp(a-ce,0),len(p))\nnp.savez('o/sport_g.npz',p=(p-ce).reshape(-1,3).astype('f4'),n=n.reshape(-1,3).astype('f4'),c=c.reshape(-1,4).astype('f4'))\n"
open('sg_run.py','w').write(t)
