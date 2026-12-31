import './gfx.js'; import { Q } from './gfx.js';
const M = await import({ subok: './subok.js', sub: './subok2.js', gamit: './subok3.js', gamit2: './subok4.js', sheet: './sheet.js', cast: './cast.js', story: './story.js', thumb: './thumb.js' }[Q.get('mode') || 'story']);
await document.fonts.load('20px Lilita'); window.renderFrame = (f) => { M.frame(f); return true; }; window.TOTAL = M.TOTAL; window.KT = M; window.ready = true;
