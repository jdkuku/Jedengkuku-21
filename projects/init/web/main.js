import './gfx.js'; import { Q } from './gfx.js';
const M = await import({ subok: './subok.js', sheet: './sheet.js', story: './story.js', thumb: './thumb.js' }[Q.get('mode') || 'story']);
await document.fonts.load('20px Lilita'); window.renderFrame = (f) => { M.frame(f); return true; }; window.TOTAL = M.TOTAL; window.KT = M; window.ready = true;
