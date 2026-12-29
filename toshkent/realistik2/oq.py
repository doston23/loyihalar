# oqshom varianti: sc.py -> sq.py
import re
H='/tmp/claude-0/s/154332433481/scratchpad/ph/hd/kloofendal_48d_partly_cloudy_puresky.hdr'
open('osq.osl','w').write('''shader osq(color Sky=0,vector Dir=0,float Az=0,output color C=0){vector d=normalize(Dir);float az=atan2(d[0],d[1]);float el=asin(clamp(d[2],-.01,1));float uq=(az-Az)/6.2831853+214./360.;color c=min(texture("%s",uq-floor(uq),.5+el/3.14159265),color(9));
 float mx=max(c[0],max(c[1],c[2])),mn=min(c[0],min(c[1],c[2]));float cl=smoothstep(.45,.9,mn/max(mx,1e-4));float l=.3*c[0]+.6*c[1]+.1*c[2];float s=.5+.5*cos(az-Az);float lo=exp(-max(el,0)*3.2);
 color cc=mix(color(1.02,.66,.62),color(1.5,.82,.42),s)*l;color sk=c*mix(color(.62,.80,1.05),color(1.0,.8,.7),s*.5);
 color g=mix(sk,cc,cl*.9);color hz=mix(color(1.05,.68,.66),color(2.6,1.35,.55),s*s)*.9;C=mix(g,hz,lo*lo*.72)+color(.10,.045,.03)*lo;}'''%H)
s=open('sc.py').read()
def q(a,b,n=1):
    global s;assert s.count(a)>=1,a;s=s.replace(a,b)
q("'osm.osl'","'osq.osl'");q("bg.inputs[1].default_value=2.3","bg.inputs[1].default_value=1.15")
q("sl.energy=7.2","sl.energy=6.4");q("(1,.70,.44) if SUNEL<18","(1,.60,.30) if SUNEL<18")
open('sq.py','w').write(s)
