# Kotse in Remotion

Remotion puts the film together: picture, captions, titles and sound on one timeline. The picture comes from the three.js world in `../web`, drawn frame by frame by `src/World.tsx`.

```
npm install
npm run dev                                         # Remotion Studio
npm run render -- ActingTest out/test.mp4           # full video
npm run render -- ActingTest out/part.mp4 --frames=0-99
```

- `sync-world.mjs` copies the world and the shared modules of the earlier films into `public/world`. The commands above run it first. Edit `../web`, never the copies.
- `render-parts.sh` draws a long video in parts, each in its own browser, then joins them. Use it for the film: all tabs of one browser share one processor core here, so one big render is about three times slower.
- `public/audio` holds the voice, music and mixes. It is not in Git. For the acting test, `../test/sound.sh` makes `test.wav` (and `group.wav` for the cast test); without it, render with `--props='{"sound":false}'`.
- `remotion.config.ts` uses the browser of the cloud container when it is there, because Remotion's own browser cannot be downloaded in it.
