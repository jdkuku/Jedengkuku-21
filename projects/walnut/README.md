# Walnut (long-form, 16:9, 6:36)

Ang buong kuwento ng walnut na nagpabagsak ng tren: ang problema ng kapitan, ang bata at ang walnut, ang plano, ang gabi sa baybayin, ang pagsagwan pabalik, at ang tren sa bandila.

Karton na mga tauhan (2D na cutout) sa 3D na mundo, kapareho ng `../torpedo`. Walang totoong watawat, insignia o logo; ang bandila ay pennant na may isda, mga barko at isang tren. Ang switch ay ipinapakita lang hanggang sa sinasabi ng script.

## Mga bahagi

| Oras | File | Laman |
|---|---|---|
| 0:00 – 0:20 | `web/k1.js` | Hook: tren sa gabi, pagsabog, walnut |
| 0:20 – 0:47 | `web/k2.js` | Submarine sa ilalim ng dagat, periskopyo |
| 0:47 – 1:12 | `web/k3.js` | Ang mga tren sa baybayin at ang torpedo |
| 1:12 – 1:25 | `web/k4.js` | Ang problema: may kailangang maiwan |
| 1:25 – 1:43 | `web/k5.js` | **Diyalogo na naka-lipsync**: Hatfield at kapitan |
| 1:43 – 2:03 | `web/k6.js` | Ang bata, ang riles at ang walnut |
| 2:03 – 2:30 | `web/k7.js` | Pagpili ng walo, lata ng atsara |
| 2:30 – 3:10 | `web/k8.js` | Ulap sa buwan, 950 yarda, mga bangkang goma |
| 3:10 – 3:41 | `web/k9.js` | Baybayin, water tower, tulog na guwardiya |
| 3:41 – 4:15 | `web/k10.js` | Hukay, unang tren, dapa |
| 4:15 – 4:45 | `web/k11.js` | Pagkabit, takbo pabalik, kalahati na sa dagat |
| 4:45 – 5:05 | `web/k12.js` | Sagwan nang todo, 1:47 AM |
| 5:05 – 5:29 | `web/k13.js` | Pagsabog, 200 talampakan, bilang ng mga bagon |
| 5:29 – 5:56 | `web/k14.js` | 1:52 AM, lahat ng walo nakabalik |
| 5:56 – 6:07 | `web/k15.js` | Bandila na may tren |
| 6:07 – 6:36 | `web/k16.js` | Wakas: timbangan, huling tanong ng kapitan (naka-lipsync) |

`web/bigkas.js` ang lip-sync (hugis ng bibig mula sa oras ng bawat titik), `web/mundo2.js` ang ilalim ng dagat at mga bagong set, `web/bilis.js` ang mas mabilis na pagguhit (parehong larawan, mas kaunting trabaho).

## Pagpapatakbo

    PROJ=walnut:torpedo:init:karton:kariton:kotse:yero:palayok:tubo   # buong path ang bawat isa
    node ../bote/render.mjs <frames> 0-605 1920 1 "&ar=1.7777778&mode=story&ch=1"
    python3 ../karton/labo.py <frames> <malabo> 0-78,79-144,...       # motion blur, isang saklaw bawat kuha
    PROJ=. python3 ../bote/mix.py voice.mp3 sfx music mix.wav 396.356
    LUT=grade.cube PRE="eq=..." ./finish.sh <malabo> mix.wav walnut.mp4 396.356

Wala sa repo ang boses at ang `web/timing.json` (oras ng mga salita at titik).

Musika: "Fearless Sailors", "Lost City", "Royal Troops", "Settlers' Routine", "Musicbox", "Rainy Day", "Sunrise", "Wagon Wheels", "Tailwind", "Founders", FreeCol soundtrack nina Alexander Zhelanov at Stian Grenborgen, CC BY 4.0 (ilagay ang pangalan nila saanman i-post); mga effects CC0.

## Thumbnails (YouTube, 1920 x 1080)

`web/thumb.js` ang mga eksena (`?mode=thumb`): frame 0 "WALNUT VS TREN?!", frame 1 "MAY BANTAY?!", frame 2 "'WAG GAGALAW!". Iguhit ang bawat isa nang tatlong beses sa lapad na 3840: buo, walang tao (`&wala=1`), at tao na walang anino (`&wala=2`, para malinis ang gilid). Saka:

    python thumb.py <buo> <walang tao> <out.jpg> walnut|bantay|dapa <walang anino>

`thumb.py` ang naglalagay ng ilaw, baga at headline sa likod ng mga ulo; ang mga gamit sa titik ay kay `../init/thumb.py`. Tingnan din sa lapad na 480: ganoon kaliit sa telepono. Walang mahalaga sa kanang-ibaba, doon ang oras ng YouTube.
