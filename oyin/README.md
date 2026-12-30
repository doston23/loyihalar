# GTA IN TASHKENT

Brauzerda o'ynaladigan ochiq dunyo o'yini: butun Toshkent shahrining haqiqiy xaritasi (633 km², 13 tuman, 5 325 km yo'l, 376 ming bino). Shahar o'yinchi atrofida bo'lak-bo'lak yuklanadi.

Ishga tushirish: shu papkada `python3 -m http.server`, so'ng brauzerda `http://localhost:8000`.

| Fayl | Vazifasi |
| --- | --- |
| `oyin.js` | asosiy o'yin: boshqaruv, tirbandlik, politsiya, vazifalar, kamera, xarita |
| `dunyo.js` | shahar: binolar, yo'llar, daraxtlar, osmon, teleminora, mehmonxona |
| `fizika.js` | Jolt Physics: mashina va odam fizikasi |
| `odamlar-ish.js` | piyodalar (Recast, alohida oqimda) |
| `yollar.js` | yo'l tarmog'i va marshrut topish |
| `modellar.js`, `ovoz.js` | modellar; haqiqiy motor yozuvlari (`motor.wav`), har bir rusumning o'z kuyi (`*.mp3`) |
| `kocha.js` | ko'cha tafsilotlari: bordyur, zebra, belgilar, haqiqiy nomli bekatlar, ko'cha nomi lavhalari |
| `navigator.js` | burilishlar, masofa va asfaltdagi yo'nalish chizig'i |
| `maskan.js` | Magic City va Tashkent City: qal'a, favvoralar, harflar (bezaklari taxminiy) |
| `birga.js`, `peerjs.min.js` | sherik bilan o'ynash: Claude ichida `room`, oddiy saytda brauzerdan brauzerga |
| `shahar.json`, `sh/` | butun shahar yo'llari va nomlari; 123 ta hudud (binolar, daraxtlar, yer niqobi) |
| `qurish/` | xarita va modellarni tayyorlagan skriptlar |

## Manbalar va litsenziyalar

- Xarita: © OpenStreetMap contributors, Overture Maps Foundation, Microsoft ML Buildings, ODbL.
- Mashinalar (Sketchfab, CC BY 4.0; soddalashtirilgan, shakli va rangi o'zgartirilgan): [Chevrolet Damas](https://sketchfab.com/3d-models/70f8556e4b3840e7b975f0e000b54757), own.guest; [Daewoo - Nexia\Cielo](https://sketchfab.com/3d-models/90006f59fd594d2b95f1469f651491f1), SevKa; [Chevrolet Malibu Premier 2022](https://sketchfab.com/3d-models/55aa80115ee04aa79c802f3baf454326), Type_S; [2009 Chevrolet Aveo](https://sketchfab.com/3d-models/0b2cf39c664043ccbdb5fa0261ae5644), creativelion (Gentra uchun); [Chevrolet Cruze 2011](https://sketchfab.com/3d-models/c532af3fb6c74b7bb4a85cec6cd48e33), alexnazario63 (Cobalt uchun); [Chevrolet Aveo Sonic 2012](https://sketchfab.com/3d-models/ea9b76d859204ed0a954a2afe55319a7), _the.render.box_ (Spark uchun); [Citroen C1](https://sketchfab.com/3d-models/334053c217c749c2ab12f664050c9435), 3DDomino (Matiz uchun); [Old Car - VAZ 2107](https://sketchfab.com/3d-models/91270dab9d1a47c7ba7ffaaf8c8b0beb), prephonat.
- Motor tovushlari (freesound.org, CC0): Chippy569, AlexanderChe, craigsmith, jackthemurray.
- "Car Concept", Eric Chadwick va Darmstadt Graphics Group, Khronos glTF Sample Assets, CC BY 4.0; soddalashtirilgan.
- Poly Haven (CC0): yuzalar, osmon. MakeHuman (CC0): odamlar. Mixamo: harakatlar.
- three.js, Jolt Physics (JoltPhysics.js), Recast Navigation, meshoptimizer, PeerJS (Michelle Bu, Eric Zhang): MIT.
- Mashinalardagi kuylar: shu loyiha uchun yozilgan, `qurish/musiqa/yoz.py` hisoblab yaratadi.

Mustaqil muxlis loyihasi. Rockstar Games, Take-Two va boshqa kompaniyalar bilan bog'liq emas, ularning o'yinlaridan hech narsa olinmagan.
