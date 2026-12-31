# Torpedo (Short, 60.1 s)

Isang kapitan ng submarine ang gustong magpabagsak ng tren. Hindi umaakyat sa baybayin ang torpedo, kaya walnut ang naging sagot: ang mismong bigat ng tren ang pipindot sa switch.

Karton na mga tauhan (2D na cutout) sa 3D na mundo. Walang pangalan ng totoong tao, watawat, insignia o logo. Ang switch ay ipinapakita lang hanggang sa sinasabi ng script: may maliit na switch sa ilalim, bumabaluktot ang riles.

## Storyboard

| Oras | Boses | Kuha |
|---|---|---|
| 0.0 – 2.1 | Gusto ng kapitan na pabagsakin ang isang | Loob ng submarine: nakadikit ang mata ng kapitan sa periskopyo, ngumingisi, kinuyom ang kamao |
| 2.1 – 3.4 | tren… gamit ang | Tanaw sa periskopyo: umuusok na tren sa baybayin, sunod ang krus sa makina |
| 3.4 – 4.6 | submarine! | Malawak: submarine sa ibabaw ng dagat, kapitan sa tore, tren sa malayo |
| 4.6 – 6.9 | Pero hindi umaakyat sa baybayin ang torpedo | Torpedong sumadsad sa buhangin, tumigil, umikot pa ang elisi; nakatingin ang alimango |
| 6.9 – 7.4 | | Kapitan: nahulog ang panga, naging violet |
| 7.4 – 10.6 | Buti na lang, may sikreto ang isang tripulante | Loob: nag-iisip ang lahat; sa likod may nakangiting tripulante, humakbang pasulong |
| 10.6 – 12.4 | gamit ang walnut | Malapitan: bumukas ang palad, may walnut |
| 12.4 – 15.7 | Taong 1945 | Mesa ng mapa, laruang tren, malalaking numero |
| 15.7 – 19.6 | Pasabugin ang riles, pero ang maiiwan para pumindot | Laruang riles at bomba; isang tao lang ang naiwan sa pindutan, lumalayo ang bangka |
| 19.6 – 21.3 | hindi na makakauwi | Hanay ng tripulante: sabay na umatras ang lahat, isa ang naiwan |
| 21.4 – 23.2 | "Paano kung ang tren ang pumindot?" | Tripulante, itinaas ang laruang tren |
| 23.4 – 24.0 | "Paano?" | Kapitan, lapit ang mukha |
| 24.2 – 26.2 | "Tulad ng pagbasag ko ng walnut." | Piniga ang walnut sa ilalim ng riles-rilesan: basag |
| 26.3 – 31.2 | Hatinggabi, walong lalaki ang sumagwan… lata ng atsara | Dalawang bangkang goma sa liwanag ng buwan; malaking lata ng ATSARA |
| 31.3 – 34.9 | Umakyat ang isa sa water tower, poste pala ng kalaban | Akyat sa hagdan, silip: may guwardiya |
| 34.9 – 37.2 | Suwerte, tulog ang guwardiya | Humihilik; dahan-dahang bumaba |
| 37.3 – 40.3 | Habang naghuhukay sila, biglang yumanig ang lupa | Hukay sa ilalim ng riles, tumatalon ang graba, ilaw sa mukha |
| 40.4 – 44.1 | Dumapa sila sa damuhan… | Talon sa damo, dumaan ang tren sa harap ng kamera, lumipad ang gora |
| 44.2 – 48.1 | ikinabit niya ang maliit na switch | Malapitan: switch sa ilalim ng riles |
| 48.2 – 53.0 | Dahil sa bigat… parang walnut na nababasag! | Hiwang tanaw: gulong, baluktot na riles, basag na walnut |
| 53.3 – 56.6 | Kalahati na sila pabalik… susunod na tren | Bangka sa gitna ng dagat, sipol, lingon ang lahat |
| 56.7 – 58.3 | Sumagwan sila nang todo | Sagwan nang todo, kumakaway ang kapitan |
| 58.3 – 60.1 | habang bumaluktot ang riles | Riles, switch, liwanag sa mukha ng kapitan sa periskopyo: balik sa unang kuha |

## Mga file

| file | laman |
|---|---|
| `web/b1.js` – `web/b4.js` | ang mga kuha, bawat kilos nasa mismong salita |
| `web/cast.js`, `web/tauhan3.js` | mga tauhan: kapitan, Tino, pitong kasama, guwardiya |
| `web/loob.js`, `web/submarino.js` | loob at labas ng submarine |
| `web/tren.js`, `web/riles.js` | tren sa singaw; riles na bumabaluktot sa bigat, hukay, graba |
| `web/dagat.js`, `web/bukid.js`, `web/usok.js` | dagat na may bula, damuhan sa gabi, usok at singaw |
| `web/gamit6.js` – `web/gamit8.js` | lata ng atsara, switch, walnut, sagwan, pala, parol, palaso, laruang tren |
| `cues.py` | mga tunog at musika, hinahalo ng `../bote/mix.py` |

Wala sa repo ang boses at ang `web/timing.json` (oras ng mga salita).

## Pagpapatakbo

    bash render_all.sh <frames> 0-1802 1080 "&mode=story&ch=1,2,3,4"
    python3 ../karton/labo.py <frames> <malabo> 0-63,64-102,...        # motion blur, isang saklaw bawat kuha
    PROJ=. python3 ../bote/mix.py voice.mp3 sfx music mix.wav 60.11
    PROJ=. PRE="eq=gamma=1.22:saturation=1.04:enable='between(t,26.35,59.4)'" LUT=grade.cube ../bote/finish.sh <malabo> mix.wav torpedo.mp4 60.11

`captions_y.json`: taas ng caption sa mga kuhang may mukha o bagay sa karaniwang puwesto. Ang `PRE` ay nagpapaliwanag ng gabi para sa cellphone.

Unang frame ng bawat kuha: 0 64 103 140 206 224 319 372 472 531 591 642 701 726 791 846 939 999 1048 1120 1213 1326 1446 1539 1597 1701 1758 1783 1797.

Musika: "Fearless Sailors" at "Lost City", FreeCol soundtrack nina Alexander Zhelanov at Stian Grenborgen, CC BY 4.0 (ilagay ang pangalan nila saanman i-post); mga effects CC0.

## Thumbnails
`web/thumb.js` (`&mode=thumb`, frames 0-2) holds the poster scenes. Render them at 2160 px wide three times: plain, with `&wala=1` (no people) and with `&wala=2` (people without shadows, for a clean outline). `thumb.py <plain> <no people> <out.jpg> <walnut|pindot|tren> <no shadows>` adds light, sparks and the headline; it uses the lettering tools of `../init/thumb.py`.
