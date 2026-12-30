// meshoptimizer: weld -> simplify (LOD) -> siqish -> modellar.json (base64)
import fs from 'fs';import {MeshoptSimplifier as S,MeshoptEncoder as E} from 'meshoptimizer';
await S.ready;await E.ready;const I=JSON.parse(fs.readFileSync('r/i.json')),out={};
const rd=(f,k)=>{const b=fs.readFileSync(`r/${f}.${k}`),t={'<f4':Float32Array,'|u1':Uint8Array,'<u4':Uint32Array}[I[f][k][0]];return new t(b.buffer.slice(b.byteOffset,b.byteOffset+b.length))};
const f32=(a,n)=>{const o=new Int16Array(a.length);let m=0;for(const v of a)m=Math.max(m,Math.abs(v));for(let i=0;i<a.length;i++)o[i]=Math.round(a[i]/m*32767);return[o,m]};
const enc=(arr,cnt)=>{const by=arr.BYTES_PER_ELEMENT*arr.length/cnt,st=(by+3)&~3,b=new Uint8Array(cnt*st),s=new Uint8Array(arr.buffer,arr.byteOffset,arr.byteLength);for(let i=0;i<cnt;i++)b.set(s.subarray(i*by,i*by+by),i*st);return[Buffer.from(E.encodeVertexBuffer(b,cnt,st)).toString('base64'),st]};
function go(f,lods){const A={};for(const k in I[f])A[k]=rd(f,k);let n=A.p.length/3,ix=A.i;const keys=['p','n','c','u','o','j','w'].filter(k=>A[k]),q={};
 // payvandlash
 {const m=new Map,re=new Uint32Array(n),fr=[];for(let i=0;i<n;i++){let s='';for(const k of keys){const w=A[k].length/n;for(let j=0;j<w;j++)s+=Math.round(A[k][i*w+j]*(k=='p'?2000:k=='n'?24:k=='u'?4096:k=='o'?12:k=='j'?1:200))+','}let g=m.get(s);if(g===undefined){g=fr.length;m.set(s,g);fr.push(i)}re[i]=g}
  ix=ix?ix.map(i=>re[i]):re;for(const k of keys){const w=A[k].length/n,o=new A[k].constructor(fr.length*w);fr.forEach((i,g)=>o.set(A[k].subarray(i*w,i*w+w),g*w));A[k]=o}n=fr.length}
 const L=lods.map(([t,e,sl])=>{const target=Math.min(ix.length,t*3);if(target>=ix.length)return ix;const col=A.c||A.u,cw=A.c?4:2,at=new Float32Array(n*(3+cw));for(let i=0;i<n;i++){at.set(A.n.subarray(i*3,i*3+3),i*(3+cw));at.set(col.subarray(i*cw,i*cw+cw),i*(3+cw)+3)}let r=S.simplifyWithAttributes(ix,A.p,3,at,3+cw,[.4,.4,.4,...Array(cw).fill(A.c?1:1.5)],null,target,e,[])[0];if(r.length>target*1.35&&sl)r=S.simplifySloppy(ix,A.p,3,null,target,.2)[0];return r});
 // faqat ishlatilgan nuqtalar
 const all=new Uint32Array(L.reduce((a,l)=>a+l.length,0));let o=0;const rg=L.map(l=>{all.set(l,o);o+=l.length;return[o-l.length,l.length]});const[rm,un]=E.reorderMesh(all.slice(),true,true);// reorder butun ro'yxatda — LODlar aralashmasin
 const re=new Int32Array(n).fill(-1);let u=0;for(let i=0;i<all.length;i++){if(re[all[i]]<0)re[all[i]]=u++;all[i]=re[all[i]]}
 const D={n:u,l:rg,a:{}};for(const k of keys){const w=A[k].length/n;const c=new A[k].constructor(u*w);for(let i=0;i<n;i++)if(re[i]>=0)c.set(A[k].subarray(i*w,i*w+w),re[i]*w);
  if(k=='j')D.a[k]=['u1',w,1,...enc(c,u)];else{const[z,m]=f32(c);D.a[k]=['i2',w,m,...enc(z,u)]}}
 D.i=Buffer.from(E.encodeIndexSequence(new Uint8Array(all.buffer),all.length,4)).toString('base64');D.ic=all.length;for(const k of['jp','rb'])if(A[k])D[k]=[...A[k]].map(v=>+v.toFixed(5));out[f]=D;console.log(f,'nuqta',u,'uchburchak',(A.i?A.i.length:I[f].p[1][0])/3,'->',L.map(l=>l.length/3).join(' / '))}
for(const k of ['damas','nexia','malibu','gentra','cobalt','spark','matiz','jiguli']){go(k,[[k=='jiguli'?20000:30000,.02]]);go(k+'_o',[[1500,.02]]);go(k+'_f',[[6500,.05],[1100,.4,1]]);go(k+'_g',[[2200,.04],[420,.2],[64,1,1]])}
go('sport',[[26000,.02],[1600,.3,1]]);go('sport_g',[[4200,.03],[120,1,1]]);
for(const c of 'abcdem')go('odam_'+c,[[c=='a'?9000:4200,.04],[900,.5,1]]);
fs.writeFileSync('../web/modellar.json',JSON.stringify(out));console.log((fs.statSync('../web/modellar.json').size/1e6).toFixed(2),'MB')
