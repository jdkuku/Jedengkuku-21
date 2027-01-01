# Toon Short Kit v2

Isang buong gawaan ng animated video: script at voiceover ang papasok, tapos na MP4 ang lalabas. Ito ang mismong engine ng mga video na "Kariton", "Heat Purge", "Torpedo" at "Walnut".

*(English: a complete machine for animated Shorts and long-form videos. AI agents: read `SKILL.md` first.)*

## Ano ang bago sa v2

- **Mga bagong tauhan (style na "karton")**: patag na tao na may makapal na outline, iba-ibang kulay ng balat, sumbrero, buhok, bigote at balbas. May tunay na siko, tuhod, balikat at bigat ang kilos.
- **Mas totoong mundo**: tunay na anino, ilaw, texture at lalim. Tatlong lugar: kalye sa baryo, abenida na may mga kotse, at baybayin na may riles, tren at submarine.
- **Lip-sync**: bumubuka ang bibig ayon sa bawat letra ng boses.
- **Mas malinis na galaw**: awtomatikong in-between kapag tumatalon ang braso, at motion blur bawat eksena.
- **Ulan, basang lupa at mga lubak na sumasalamin**, color grade, at pagpapaliwanag ng madilim na eksena para sa phone.
- **Mas magandang thumbnail**: headline na nasa likod ng ulo ng tauhan.
- **Tatlong buong halimbawa**: Heat Purge, Torpedo (Shorts) at Walnut (long-form, 16:9).
- Nandito pa rin ang dating style na puting bilog na ulo ("bilog").

## Sa Android phone

1. Pindutin ang ZIP, tapos **Download**. Mapupunta ito sa **Downloads**.
2. Buksan ang **Files** (Files by Google o My Files), hanapin ang ZIP, pindutin, tapos **Extract**.
3. Pindutin ang `BASAHIN.html` at buksan sa Chrome. Nandoon ang gabay na ito at ang mga larawan ng lahat ng tauhan, mukha at kilos.

Ang phone mismo ay hindi makakapag-render ng video. Ibigay ang ZIP sa AI na may sariling computer o terminal (i-upload o ilagay sa GitHub), o ilipat sa computer mo. Kung chat lang ang AI, ang maliit na ZIP (`toon-short-kit-v2-lite.zip`) ang i-upload.

## Ano ang laman

| Folder o file | Para saan |
|---|---|
| `SKILL.md` | ang **skill**: buong instructions para sa AI, hakbang-hakbang |
| `docs/` | paliwanag: `KARTON.md` (bagong style), `ENGINE.md` (dating style), `STYLE.md`, `LESSONS.md` (mga dating mali), `NEW_CAST.md` |
| `karton/` | ang bagong mga tauhan, ilaw, anino, texture at lip-sync |
| `engine/` | ang pinakapuso (three.js): render, captions, halo ng tunog, grade, at ang dating style |
| `worlds/` | ang mga lugar: abenida, baybayin, bukid (ang kalye ay nasa `engine/`) |
| `films/karton_template/` | maikling panimulang video sa bagong style |
| `films/heat_purge/`, `torpedo/`, `walnut/`, `kariton/` | mga buong video bilang halimbawa (wala ang boses mo rito, sinadya ko) |
| `sounds/` | 1,189 na sound effects at apat na musika; listahan sa `sounds/SOUNDS.md` |
| `examples/` | mga larawan: tauhan, pose, mukha, sumbrero, thumbnail |
| `kit.py` | ang nag-iisang command |

## Paano gamitin sa ibang AI

**1. AI na may terminal** (Claude Code, Codex CLI, Gemini CLI, Cursor, Windsurf at iba pa). Ito ang pinakamaganda, dahil kaya nitong mag-render.
1. I-unzip ang kit at buksan ang folder na ito sa AI.
2. I-paste ang laman ng `PROMPT.txt`, tapos ibigay ang script at voiceover.

**2. AI na chat lang** (walang terminal). I-upload ang maliit na ZIP, o ang `SKILL.md`, ang mga file sa `docs/` at ang `films/karton_template/web/k1.js`. Kaya nitong isulat ang script, storyboard at mga eksena, pero **ikaw ang magpapatakbo** ng mga command sa computer. Hindi nito kayang gumawa ng MP4 nang mag-isa.

**3. Claude bilang skill.** Ang `SKILL.md` ay nasa tamang ayos na para sa skills folder: ilagay ang buong folder sa `.claude/skills/toon-short-kit/`.

## Paano patakbuhin sa computer

Kailangan: [Node 18+](https://nodejs.org), Python 3.9+ at [ffmpeg](https://ffmpeg.org/download.html). Windows, Mac o Linux. Hindi kailangan ng malakas na graphics card.

```
python kit.py setup                          # isang beses lang: titingnan at ilalagay ang kulang
python kit.py preview karton_template 0-120  # maliit na video, para makita kung gumagana

python kit.py new unang_video                # bagong video (--wide kung 16:9, --style bilog kung dating style)
#   ilagay ang script sa films/unang_video/script.txt at ang boses sa films/unang_video/voice.mp3
python kit.py timing unang_video
#   isulat ang mga eksena sa films/unang_video/web/k1.js (ito ang trabaho ng AI)
python kit.py dry unang_video                # mabilis na hanap ng mali
python kit.py stills unang_video             # tingnan ang mga eksena
python kit.py all unang_video                # lahat hanggang MP4, nasa films/unang_video/out/
```

Kung `python3` ang gamit ng computer mo, iyon ang isulat sa halip na `python`.

## Dapat mong malaman

- **Bilis:** sa computer na 4 ang core at walang graphics card, mga 1 hanggang 2 oras ang 60 segundong Short sa bagong style (15 hanggang 20 minuto sa dating style). Ang mahabang video ay halos buong araw. Kapag naputol, ulitin lang ang command; itutuloy nito ang naiwan.
- **Numero sa script:** isulat na `[nineteen forty-five|1945]`. Ang una ay kung paano binibigkas, ang ikalawa ay ang lalabas sa caption.
- **Tamang-tamang sabay ng boses at bibig:** pinakamaganda kapag may speech model (`pip install onnxruntime`, tapos `python tools/timing.py --get-model`, 290 MB). Kung wala, hinuhulaan ang salita sa pagitan ng mga paghinto ng boses; pakinggan mo ang preview.
- **Musika:** ilagay sa description ang credit na nasa `LICENSES.md`.
- **Ang boses mo** ay wala sa kit. Kapag ibinahagi mo ang kit, walang kasamang recording.
