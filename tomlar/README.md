# Tomlar bo'ylab quvish: harakat sinovi

Three.js sahna: to'sinlar ustida yugurish, salto, qoziqlar orqali tomga chiqish.
`scene.js` sahna va harakatlar, `render.cjs` kadrlar, `jump.cjs` harakatdagi keskin sakrashlarni o'lchaydi.
Naqshlar va osmon `shahzoda/tex.py` dan olinadi. `Xbot.glb` three.js namunalaridan.

Yakuniy ko'rinish: `tex2.py` (devor, tosh yo'l, yog'och, gilam naqshlari), `scene2.js` (ko'cha, kiyim, kino yorug'ligi), `kadr.cjs` (bitta kadr).
Kamera: `CS="vaqt,x,y,z,qarash x,y,z" node kadr.cjs 1080 chiqish/ 8.4`

Kino varianti: `sky2.py` (osmon) → `scene3.js` (8 kadr, sekinlashuv, fokus, plyonka rangi) → `render_kino.cjs` (24 kadr/s) → `ev.cjs` (voqealar vaqti) → `ovoz.py` (musiqa va tovush).
