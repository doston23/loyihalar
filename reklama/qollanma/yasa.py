# python3 yasa.py: qollanma.html va promptlar.txt ni yasaydi
import html,os
SAHIFA=os.environ.get('SAHIFA','')  # Instagram nomi, masalan @nom
P={
'1A':('Bitta reklama videosi (oddiy matn)','''Use the attached video as a style reference only.
Make a 10-second vertical promo (1080x1920, 60 fps)
for my business: [BUSINESS TYPE].
Use my attached photos as the products.

Style: white background, grayscale 3D objects, soft
shadows, big kinetic typography, fast transitions.
Use color only once, at the key moment.

On-screen text in Uzbek (Latin):
1. [HOOK]
2. [TWIST]
3. [CALL TO ACTION]

Audio: sound effects only. No voice, no music.
Do not copy logos or footage from the reference.
Check for overlapping text, then send the MP4.'''),
'1B':('Xuddi shu prompt (JSON)','''{
  "task": "10-second vertical promo video",
  "reference": "attached video, style only",
  "business": "[BUSINESS TYPE]",
  "products": "my attached photos",
  "format": {"size": "1080x1920", "fps": 60},
  "style": {
    "background": "white",
    "objects": "grayscale 3D, soft shadows",
    "text": "big kinetic typography",
    "transitions": "fast, blurred",
    "color": "only once, at the key moment"
  },
  "text_uz": ["[HOOK]", "[TWIST]", "[ACTION]"],
  "audio": "sound effects only",
  "avoid": ["logos or footage from reference",
            "overlapping text"],
  "output": "MP4"
}'''),
'2A':('4 ta videoni birlashtirish (oddiy matn)','''Combine my 4 videos into one 10-second reel, 1080x1920.
Show all 4 at the same time in a 2x2 grid.
Warm cream background, small rounded corners.
Put a dark label in the center with this Uzbek text:
"[LINE 1] / [LINE 2] / [LINE 3]"
The label must not cover text inside the videos.
Use the sound of video [NUMBER] only.'''),
'2B':('Xuddi shu prompt (JSON)','''{
  "task": "combine 4 videos into one reel",
  "format": {"size": "1080x1920", "seconds": 10},
  "layout": "2x2 grid, all visible at once",
  "background": "warm cream",
  "label": ["[LINE 1]", "[LINE 2]", "[LINE 3]"],
  "rule": "label must not cover text in the videos",
  "audio": "video [NUMBER] only"
}''')}
FIX=[('Matn rasm ustiga chiqib qolsa','Text overlaps the image in scene 2. Fix the spacing.'),('Matnni o‘qib ulgurmasangiz','Keep each text on screen at least 1 second.'),('Tovush ko‘p bo‘lsa','Keep only the main sound effects.'),('Rang ko‘p bo‘lsa','Make everything grayscale except the final object.'),('Brend qo‘shish uchun','Add my logo and phone [NUMBER] to the last scene.')]
with open('promptlar.txt','w') as f:
    f.write('TAYYOR PROMPTLAR\n[QAVS] ichidagi joylarni o‘zingiznikiga almashtiring.\n')
    for k,(t,p) in P.items():f.write(f'\n\n===== {k}. {t} =====\n\n{p}\n')
    f.write('\n\n===== TUZATISH UCHUN QISQA PROMPTLAR =====\n')
    for a,b in FIX:f.write(f'\n{a}:\n{b}\n')
im=lambda n,c='':f'<figure><img src="kadr/{n}.jpg">{f"<figcaption>{c}</figcaption>" if c else ""}</figure>'
pr=lambda k:f'<div class="pr"><div class="pt">{P[k][0]}</div><pre>{html.escape(P[k][1])}</pre></div>'
pg=[]
def page(b,c=''):pg.append((b,c))
page(f'<div class="eyb">Boshlovchilar uchun qo‘llanma</div><h1>Claude bilan reklama videosi yasash</h1><p class="lead">Montaj dasturisiz. Bitta namuna video va bitta aniq so‘rov bilan.</p><div class="row4">{im("k3")}{im("d2")}{im("o3")}{im("t4")}</div>'+(f'<div class="ig">{SAHIFA}</div>' if SAHIFA else ''),'dark')
page('''<h2>Nima kerak bo‘ladi?</h2><ol class="big"><li><b>Claude’ning pullik tarifi.</b> Claude Code bulutda Pro va undan yuqori tariflarda ishlaydi.</li><li><b>GitHub akkaunti.</b> Bepul. Birinchi kirishda Claude uni ulashni so‘raydi.</li><li><b>Namuna video.</b> Uslubi sizga yoqqan qisqa video.</li><li><b>Mahsulotingiz rasmlari.</b> 3–5 ta aniq surat yetadi. O‘z suratingiz har doim ishonchliroq chiqadi.</li></ol><div class="note"><b>Eslatma.</b> Har bir video tarifingizning limitidan sarflanadi. Avval bitta video qiling, keyin ko‘paytiring.</div>''')
page('''<div class="st">1-qadam</div><h2>Claude Code’ni oching</h2><ol class="big"><li><b>claude.ai/code</b> saytiga kiring. Telefonda: Claude ilovasidagi <b>Code</b> bo‘limi.</li><li>So‘rasa, <b>GitHub</b>’ni ulang. Bu bir marta qilinadi.</li><li>Saytda repozitoriy tanlashda <b>No repository</b> yoki <b>Start from scratch</b> ni bosing.</li><li>Namuna video va rasmlaringizni xabarga biriktiring.</li></ol><div class="note"><b>Repozitoriy nima?</b> Loyiha fayllari saqlanadigan papka. Birinchi videoga u shart emas.</div>''')
page(f'''<div class="st">2-qadam</div><h2>G‘oyani 3 gapga sig‘diring</h2><p>10 soniyaga uchta gap yetadi. Klinika videosi shunday tuzilgan:</p><div class="row3">{im("k1","<b>1. Ilgak.</b> Kutilmagan fakt")}{im("k2","<b>2. Burilish.</b> Mijozga aloqasi")}{im("k3","<b>3. Chaqiruv.</b> Nima qilish kerak")}</div><div class="note"><b>Sinov.</b> Gapni ovoz chiqarib o‘qing. Bir nafasda aytilmasa, qisqartiring.</div>''')
page(f'''<div class="st">3-qadam</div><h2>Promptni yuboring</h2><p><b>[QAVS]</b> ichini almashtiring: biznes turi va 3 ta gapingiz. Gaplar o‘zbekcha bo‘ladi.</p>{pr("1A")}''')
page(f'''<div class="st">3-qadam, ikkinchi usul</div><h2>JSON ko‘rinishi</h2><p>Mazmuni bir xil, faqat tartibliroq. Ikkalasidan <b>bittasini</b> yuboring.</p>{pr("1B")}''')
page('''<div class="st">4-qadam</div><h2>Ko‘ring va tuzating</h2><p>Birinchi natija kamdan-kam mukammal bo‘ladi. Har safar <b>bitta</b> narsani so‘rang:</p><div class="fx">'''+''.join(f'<div><b>{a}</b><code>{html.escape(b)}</code></div>' for a,b in FIX)+'''</div><div class="note">O‘zbekcha yozsangiz ham bo‘ladi. Claude tushunadi.</div>''')
page(f'''<div class="st">5-qadam</div><h2>4 ta videoni birlashtiring</h2><div class="two">{im("reel")}<div><p>Bitta reelsda 4 ta video birga ko‘rinadi. Tovushni <b>faqat bittasidan</b> oling, aks holda shovqin bo‘ladi.</p>{pr("2A")}</div></div>''')
page(f'''<div class="st">5-qadam, ikkinchi usul</div><h2>JSON ko‘rinishi</h2>{pr("2B")}<div class="note"><b>Markazdagi yozuv</b> uchun uch qator yetadi: nima bu, nima qilish kerak, nima oladi.</div>''')
rows=[('k3','Klinika','Yuragingiz bir kunda 100 000 marta uradi.','Siz esa unga bir marta vaqt ajrating.','Shifokorga yoziling'),('d2','Kiyim do‘koni','Siz hali gapirmadingiz.','Kiyimingiz esa gapirib bo‘ldi.','Do‘konimizda kutamiz'),('o2','O‘quv markazi','Bugun bitta so‘z. Ertaga bitta gap.','Bir yildan keyin butunlay boshqa hayot.','Hozir yoziling'),('t3','Milliy taomlar','Osh shoshilmaydi.','Olov, qozon va sabr.','Marhamat!')]
page('<h2>4 ta tayyor g‘oya</h2><div class="id">'+''.join(f'<div><img src="kadr/{i}.jpg"><section><h3>{n}</h3><p><i>Ilgak</i>{a}</p><p><i>Burilish</i>{b}</p><p><i>Chaqiruv</i>{c}</p></section></div>' for i,n,a,b,c in rows)+'</div>')
page('''<h2>Joylashdan oldin tekshiring</h2><ul class="ck"><li>Videoni ovozi bilan, telefonda ko‘rdim</li><li>Matnlarni o‘qib ulgurdim, imlo xatosi yo‘q</li><li>Oxirgi kadrda nom, telefon yoki manzil bor</li><li>Fakt va raqamlar to‘g‘ri</li><li>Boshqa brendning logotipi yoki kadri yo‘q</li><li>Muhim yozuv Instagram tugmalari ostida qolmagan</li></ul><div class="note"><b>Bugungi vazifa:</b> faqat 1 va 2-qadamni qiling. Uchta gapingizni yozib qo‘ying. Videoni ertaga boshlasangiz ham bo‘ladi.</div>'''+(f'<div class="end">Savolingiz bormi? Instagram: <b>{SAHIFA}</b></div>' if SAHIFA else ''),'')
css='''@font-face{font-family:Se;src:url(../lib/serif.woff2);font-weight:200 900}@font-face{font-family:Ar;src:url(../lib/archivo-n.woff2);font-weight:100 900;font-stretch:62% 125%}
@page{size:1080px 1350px;margin:0}*{margin:0;padding:0;box-sizing:border-box}body{font:400 33px/1.45 Ar;color:#262522}
.p{width:1080px;height:1350px;padding:84px 80px 100px;background:#f5f3ec;position:relative;overflow:hidden;break-after:page;display:flex;flex-direction:column;gap:32px}.p:last-child{break-after:auto}
.dark{background:#1f1e1d;color:#f5f3ec;justify-content:center}.eyb,.st{color:#c05f3f;font-weight:700;font-size:30px}.dark .eyb{color:#e08a6c}
h1{font:600 108px/1.04 Se;letter-spacing:-.02em;text-wrap:balance}h2{font:600 70px/1.08 Se;letter-spacing:-.015em;margin-top:-14px;text-wrap:balance}h3{font:600 38px/1.1 Se}.lead{font-size:38px;color:#d5d1c5;max-width:800px}
figure img,.id img{width:100%;display:block;border-radius:14px;box-shadow:0 6px 24px rgba(70,50,30,.2)}figcaption{font-size:29px;line-height:1.3;margin-top:18px}
.row4{display:grid;grid-template-columns:repeat(4,1fr);gap:20px;margin-top:24px}.row3{display:grid;grid-template-columns:repeat(3,1fr);gap:28px}
ol.big{list-style:none;counter-reset:a;display:grid;gap:56px;margin:24px 0}ol.big li{counter-increment:a;padding-left:92px;position:relative;font-size:42px}ol.big li:before{content:counter(a);position:absolute;left:0;top:-4px;font:600 70px/1 Se;color:#c05f3f}
.note{background:#e9e4d6;border-radius:18px;padding:30px 36px;font-size:34px}
.pr{background:#1f1e1d;color:#f5f3ec;border-radius:20px;padding:30px 34px}.pt{color:#e08a6c;font-weight:600;font-size:26px;margin-bottom:16px}pre{font:400 25.5px/1.46 "DejaVu Sans Mono",monospace;white-space:pre-wrap}
.fx{display:grid;gap:18px}.fx>div{background:#fff;border-radius:16px;padding:20px 28px;display:grid;gap:8px;font-size:30px}.fx code{font:400 25px/1.4 "DejaVu Sans Mono",monospace;color:#a34d30}
.two{display:grid;grid-template-columns:350px 1fr;gap:36px;align-items:start}.two>div{display:grid;gap:26px}.two pre{font-size:22.5px}.two p{font-size:31px}
.id{display:grid;gap:22px}.id>div{display:grid;grid-template-columns:138px 1fr;gap:32px;align-items:center}.id section{display:grid;gap:6px}.id p{font-size:28px;line-height:1.3;display:grid;grid-template-columns:140px 1fr}.id i{font-style:normal;color:#c05f3f;font-weight:600}
.ck{list-style:none;display:grid;gap:50px;font-size:40px;margin:20px 0}.ck li{padding-left:72px;position:relative}.ck li:before{content:"";position:absolute;left:0;top:5px;width:38px;height:38px;border:4px solid #c05f3f;border-radius:9px}
.ig{font:600 46px/1 Se;color:#e08a6c;margin-top:20px}.end{font-size:38px}.end b{color:#c05f3f}
.n{position:absolute;right:80px;bottom:44px;font-size:25px;color:#7a7568}'''
open('qollanma.html','w').write(f'<!DOCTYPE html><html lang="uz"><meta charset="utf-8"><title>Claude bilan reklama videosi yasash</title><style>{css}</style><body>'+''.join(f'<div class="p {c}">{b}{f"<div class=n>{i}</div>" if i else ""}</div>' for i,(b,c) in enumerate(pg))+'</body></html>')
