import base64,glob,json,sys
S=sys.argv[1];u=lambda f,m:'data:%s;base64,'%m+base64.b64encode(open(f,'rb').read()).decode()
d=dict(frames=[u(f,'image/jpeg') for f in sorted(glob.glob(S+'/fr/*.jpg'))],edges=[u(f,'image/jpeg') for f in sorted(glob.glob(S+'/eg/*.jpg'))],audio=u(S+'/a.m4a','audio/mp4'))
open('tez-montaj.html','w').write(open('app.html').read().replace('/*DATA*/','const D='+json.dumps(d)))
