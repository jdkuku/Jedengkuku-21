# Toon Short Kit

Isang buong gawaan ng animated video: script at voiceover ang papasok, tapos na MP4 ang lalabas. Ito ang mismong engine ng video na "Kariton": puting bilog na ulo, makapal na outline, totoong-totoo ang lugar, may captions, musika at sound effects.

*(English: a complete machine for animated Shorts and long-form videos. AI agents: read `SKILL.md` first.)*

## Ano ang laman

| Folder o file | Para saan |
|---|---|
| `SKILL.md` | ang **skill**: buong instructions para sa AI, hakbang-hakbang |
| `docs/` | paliwanag ng engine, ng style, ng mga dating mali at kung paano gumawa ng bagong karakter |
| `engine/` | ang **engine** (three.js): 19 na karakter, kilos, mukha, camera, ilaw, ulan, usok, captions, halo ng tunog |
| `films/kariton/` | ang buong Kariton bilang halimbawa (wala ang boses mo rito, sinadya ko) |
| `films/template/` | maikling panimulang video; dito kinokopya ang bagong video |
| `films/bukid_16x9/` | maikling halimbawa ng long-form (16:9) sa bukid, may bagyo |
| `sounds/` | 1,189 na sound effects at isang musika; listahan sa `sounds/SOUNDS.md` |
| `examples/` | mga larawan: cast, pose, mukha, thumbnail |
| `kit.py` | ang nag-iisang command |

## Paano gamitin sa ibang AI

**1. AI na may terminal** (Claude Code, Codex CLI, Gemini CLI, Cursor, Windsurf at iba pa). Ito ang pinakamaganda, dahil kaya nitong mag-render.
1. I-unzip ang kit at buksan ang folder na ito sa AI.
2. I-paste ang laman ng `PROMPT.txt`, tapos ibigay ang script at voiceover.

**2. AI na chat lang** (walang terminal). I-upload ang `SKILL.md`, ang mga file sa `docs/` at ang `films/template/web/k1.js`. Kaya nitong isulat ang script, storyboard at mga eksena (`k1.js`), pero **ikaw ang magpapatakbo** ng mga command sa computer mo. Hindi nito kayang gumawa ng MP4 nang mag-isa.

**3. Claude bilang skill.** Ang `SKILL.md` ay nasa tamang ayos na para sa skills folder: ilagay ang buong folder sa `.claude/skills/toon-short-kit/`.

## Paano patakbuhin sa computer

Kailangan: [Node 18+](https://nodejs.org), Python 3.9+ at [ffmpeg](https://ffmpeg.org/download.html). Windows, Mac o Linux. Hindi kailangan ng malakas na graphics card.

```
python kit.py setup                      # isang beses lang: titingnan at ilalagay ang kulang
python kit.py preview template 0-150     # maliit at mabilis na video, para makita kung gumagana

python kit.py new unang_video            # bagong video (dagdagan ng --wide kung 16:9)
#   ilagay ang script sa films/unang_video/script.txt at ang boses sa films/unang_video/voice.mp3
python kit.py timing unang_video
#   isulat ang mga eksena sa films/unang_video/web/k1.js (ito ang trabaho ng AI)
python kit.py stills unang_video         # tingnan ang mga eksena
python kit.py all unang_video            # render, check, tunog, captions: tapos na MP4 sa films/unang_video/out/
```

Kung `python3` ang gamit ng computer mo, iyon ang isulat sa halip na `python`.

## Dapat mong malaman

- **Bilis:** sa computer na 4 ang core at walang graphics card, mga 15 hanggang 20 minuto ang isang 60 segundong Short.
- **Tamang-tamang sabay ng boses:** pinakamaganda kapag may speech model (`pip install onnxruntime`, tapos `python tools/timing.py --get-model`, 290 MB). Kung wala, hinuhulaan ang salita sa pagitan ng mga paghinto ng boses; madalas ay tama, pero pakinggan mo ang preview.
- **Musika:** kapag ginamit ang `wagon-wheels.ogg`, ilagay sa description ang credit na nasa `LICENSES.md`.
- **Ang boses mo** ay wala sa kit. Kapag ibinahagi mo ang kit, walang kasamang recording.
