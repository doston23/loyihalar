exec(open('p10.py').read())
i=s.index("replace('#include <map_fragment>'");j=s.index(".replace('#include <normal_fragment_begin>'",i)
s=s[:i]+"replace('#include <map_fragment>',`{vec4 tc=texture2D(map,vMapUv,-.9);vec2 tz=vec2(textureSize(map,0));vec2 ex=dFdx(vMapUv*tz),ey=dFdy(vMapUv*tz);float ml=max(0.,.5*log2(max(dot(ex,ex),dot(ey,ey)))-.9);tc.a*=1.+ml*.13;diffuseColor*=tc;}`)"+s[j:]
# yaqin archa kadri
r("const K=SC.st,SH=[","const K=SC.st,TC=(()=>{const z0=bz(K[3]+2.2)-9;let b=null,q=1e9;for(const t of trees){const a=t.x-cx(t.z)-wd(t.z),d=Math.abs(t.z-z0)+Math.abs(a-4)*1.5+Math.abs(t.h-12)*.8;if(a>0&&d<q&&!trees.some(o=>o!==t&&o.x<t.x&&Math.hypot(o.x-t.x,o.z-t.z)<4)){q=d;b=t}}console.log('archa',JSON.stringify([b.x,b.z,b.h,q]));return b})(),SH=[")
i=s.index(" [K[4]-.2,");j=s.index(" [K[5]-.15,")
s=s[:i]+""" [K[3]+1.55,(b,u)=>({p:F(b,mx(-1.8,-1.2,u),mx(4.4,6.0,u),mx(-11,-14,u)),l:m3(F(b,0,1.4,16),far(b,26),.05),f:52,a:0,sh:.02,e:.82})],
 [K[4]-.2,(b,u)=>({p:[TC.x-mx(2.7,2.2,u),TC.y+mx(2.2,2.55,u),TC.z+mx(3.6,3.1,u)],l:[TC.x-mx(1.0,1.15,u),TC.y+mx(2.35,2.6,u),TC.z],f:50,a:.45,fo:mx(3.3,2.9,u),sh:.008,e:.9})],
"""+s[j:]
r("PU.uFo.value=q.k?","PU.uFo.value=q.fo?q.fo:q.k?");r("![1,4,6,7,8].includes(q.i)?","![1,5,7,8,9].includes(q.i)?")
# aks: tinch suv
r("mx(-8.4,-7.6,u),.85,mx(-2.4,1.0,u)),l:F(b,0,mx(1.55,1.75,u),mx(-.15,.05,u)),f:52,a:.6","mx(-9.6,-8.8,u),1.35,mx(-2.4,1.0,u)),l:F(b,0,mx(.95,1.05,u),mx(-.15,.05,u)),f:54,a:.12")
r("e:1.45","e:1.6")
r("SG.value[i]=ss(","SG.value[0]=ss(K[5]-.25,K[5]+.5,t)*(1-ss(K[6]-.2,K[6]-.1,t)),SG.value[i]=ss(")
r("return h*uS[1]+wk(p)","return h*uS[1]*(1.-.72*uS[0])+wk(p)");r("g2*=uS[1]*","g2*=uS[1]*(1.-.80*uS[0])*")
r("vec2 s=gl_FragCoord.xy/uR;","F=mix(F,.30+.70*F,uS[0]*uS[5]);vec2 s=gl_FragCoord.xy/uR;")
# yakuniy tiniqlik
r("vec3 c=texture2D(tA,u).rgb;c+=texture2D(tB","vec3 c=texture2D(tA,u).rgb;{vec3 m=vec3(0.);for(int i=0;i<4;i++)m+=min(texture2D(tA,u+vec2(i<2?1.:-1.,(i&1)==0?1.:-1.)*px_).rgb,vec3(4.));c=max(c+clamp((c-m*.25)*.75,-.18,.18),0.);}c+=texture2D(tB")
r("clamp(c*.80,0.,1.)","clamp(c*uEx,0.,1.)")
r("sh:.008,e:.9}","sh:.008,e:2.3}")
r("bm(h.scale(.98,1,1).translate(0,-.12,0),'blk')","bm(h.scale(.9,.6,.80).translate(0,-.02,.1),'blk')")
open('scene10.js','w').write(s)
