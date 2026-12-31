# Raketa: 10 ta so'z

"Mashina" formatidagi video: quti raketa 10 ta atama bilan kinodagidek uchishga aylanadi. Izoh so'zi: RAKETA.

Tartib: `plan.py` (ovozdan vaqtlar) → `puf.py` (tutun atlasi) → `web/` ni 8127-portda ochish → `node r.cjs 0 2` va `node r.cjs 1 2` (kadrlar) → `snd.py` (mix.wav) → `yig.py a b` (bo'laklar) → ffmpeg bilan birlashtirish. `muq.py` muqova, `pdf.py` + `pdf.cjs` PDF.

Kerak: `three` 0.170, Playwright, ffmpeg, Python (Pillow, numpy, scipy), Inter shrifti. Ovoz fayli (`p.mp3`) va kadrlar repoga qo'yilmagan.

Yer va bulut rasmlari: NASA, `three-globe` paketidan (MIT).
