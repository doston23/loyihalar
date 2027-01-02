import sys,time; sys.path.insert(0,__file__.rsplit('/',1)[0]); import bpy,sahna as S
mo,pe,out,w,spp=sys.argv[1:6]; w=int(w)
S.quril(mo,pe); S.sozla(w,w*9//16,int(spp)); sc=bpy.context.scene
from kadrlar import K; S.kamera(*K[sys.argv[6]])
sc.view_settings.view_transform='AgX'; sc.view_settings.exposure=0
sc.render.filepath=out; t=time.time(); bpy.ops.render.render(write_still=True); print('T',time.time()-t,len(bpy.data.objects))
