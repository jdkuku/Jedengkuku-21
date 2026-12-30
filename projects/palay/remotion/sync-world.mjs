// Puts the three.js world of this film into public/world: the shared modules of the earlier films first, this film's own on top.
// Run by "npm run world"; the dev and render scripts run it for you. public/world is generated: edit the sources, not the copies.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url));
const projects = path.resolve(here, "../..");
const out = path.join(here, "public/world");
const layers = ["bote", "tubo", "palayok", "yero", "kariton", "kotse", "palay"]; // later ones win

fs.rmSync(out, { recursive: true, force: true });
fs.mkdirSync(out, { recursive: true });
let n = 0;
for (const film of layers) {
  const web = path.join(projects, film, "web");
  for (const e of fs.readdirSync(web, { withFileTypes: true, recursive: true })) {
    // timing.json: when every word of the voice is spoken (only this film's)
    if (e.name === "timing.json" && film !== "palay") continue;
    if (!e.isFile() || !/(\.(js|ttf)|^(timing|film)\.json)$/.test(e.name)) continue;
    const src = path.join(e.parentPath, e.name);
    const dst = path.join(out, path.relative(web, src));
    fs.mkdirSync(path.dirname(dst), { recursive: true });
    fs.copyFileSync(src, dst);
    n++;
  }
}
console.log(`world: ${n} files from ${layers.join(" < ")}`);
