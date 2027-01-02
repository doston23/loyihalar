# Spark speedramp (Blender 5.3, Cycles)
`bash run.sh ISH_PAPKA`: `sp.py` kadrlarni render qiladi, `post.py` o'tish va rang beradi, `snd.py` 84 BPM ovoz yasaydi (oldin alohida ishga tushiriladi).
ISH_PAPKA ichida: `glb/spark.glb`, `raq/raqam.png` va `raq/pl.ttf` (raqam.py), `tex/` (asphalt_02), `ph/` (farm_road 4k HDRI, grass_medium_01, farm_soil, grass_ground; Poly Haven, CC0), `code/` (shu skriptlar).
Mashina: "Chevrolet_spark_2013", Uzbek3D, Sketchfab, CC BY 4.0 - https://sketchfab.com/3d-models/eb18b11b97834da295fc170b39fd2a84 (videoda muallifni ko'rsatish kerak).

## To'liq variant (10 kadr, 10,8 soniya, selfi qismisiz)
`sp2.py` – 10 kadr + "Vaqtni boshqarish" foni + mashina qirqimi; `tunel.py` – truba ichi; `post2.py` – panel, yomg'ir, o'tishlar, rang; `snd2.py` – ovoz.
Tartib: `r2.sh`, `tunel.py 720 1280 16 tu 223`, `yig.sh PAPKA REFERENS.mp4`. Kesimlar referens musiqasining zarblariga (81 zarb/daqiqa) tenglangan.
