import json,numpy as np,an
def qm(q):x,y,z,w=q;return np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):_,Bp,Rb=an.run('Xbot.glb')
for f in ['h_Xbot.json','h_Sold.json']:
    H=json.load(open(f));N=[b[0] for b in H['bones']];par=[b[1] for b in H['bones']]
    off=[Rb[N[par[j]]].T@(Bp[N[j]]-Bp[N[par[j]]]) if par[j]>=0 else np.zeros(3) for j in range(len(N))];hh=Bp['Hips'][1]-min(Bp['LeftToeBase'][1],Bp['RightToeBase'][1])
    for k in['walk','run']:
        a=H['an'][k];n=a['n'];Q=np.array(a['q']).reshape(n,len(N),4)/32767;h=np.array(a['h']).reshape(n,3)*hh;R={}
        for f_ in range(n):
            G=[];P=[]
            for j in range(len(N)):
                r=qm(Q[f_,j]/np.linalg.norm(Q[f_,j]))
                if par[j]<0:G.append(r);P.append(h[f_])
                else:P.append(G[par[j]]@off[j]+P[par[j]]);G.append(G[par[j]]@r)
                R.setdefault(N[j],[]).append(P[-1])
        R={k_:np.array(v) for k_,v in R.items()};L,X=R['LeftToeBase'],R['RightToeBase'];dt=a['d']/(n-1);v=np.gradient(L[:,2],dt);st=L[:,1]<L[:,1].min()+.025
        r=lambda x:np.round(x,2).tolist()
        print(f,k,'V',r(-np.median(v[st])),'d',a['d'],'oldinda chap',r(L[:,2].argmax()/(n-1)),'ong',r(X[:,2].argmax()/(n-1)),'tegish',np.where(st)[0].tolist(),n,'min y',r(L[:,1].min()),r(X[:,1].min()),'qol z',r([R['LeftHand'][:,2].min(),R['LeftHand'][:,2].max(),R['RightHand'][:,2].min(),R['RightHand'][:,2].max()]),'qol x',r([R['LeftHand'][:,0].mean(),R['RightHand'][:,0].mean()]),'bosh z',r(R['Head'][:,2].mean()-R['Hips'][:,2].mean()),'son y',r(np.ptp(h[:,1])),r(h[0]-h[-1]),'sikl farq',r(np.abs(Q[0]-Q[-1]).max()))
