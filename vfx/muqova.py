# Reel muqovasi (9:16) renderi: python muqova.py MODELS ODAMLAR CHIQISH KAMERA eni spp [qatlam...]
import sys; cam,eni,spp,*qat=sys.argv[4:]; sys.argv=sys.argv[:4]
import qatlam as Q, sahna as S, bpy, os
KM={'a':((8.3,5.3,1.75),(11.25,15,2.3),26),'b':((9.0,7.2,1.15),(11.0,15,2.35),21),'c':((7.4,2.2,2.3),(10.4,15,2.5),30)}
S.kamera(*KM[cam]); w=int(eni); h=w*16//9; sc=bpy.context.scene
def chiz(n,w=w,h=h,spp=int(spp),b=3):
    S.sozla(w,h,spp,b); sc.render.film_transparent=n!='hajm'; Q.exr(); sc.render.filepath=f'{Q.out}/muq_{cam}_{n}.exr'; bpy.ops.render.render(write_still=True); print('OK',n,flush=True)
for n in qat or ['rang']:
    Q.reset()
    if n=='clay': Q.claylight()
    elif n in('gumbaz','yolak','poyezd'): Q.guruh(n)
    elif n=='hajm': Q.vl.material_override=Q.blk; Q.wn.links.new(Q.vs.outputs[0],Q.wo.inputs[1]); chiz(n,w//2,h//2,64,1); continue
    chiz(n)
