import './gfx.js'; import './bilis.js'; import { Q } from './gfx.js';
const M = await import({ story: './story.js', subok: './subok.js', thumb: './thumb.js' }[Q.get('mode') || 'story']);
await document.fonts.load('20px Lilita'); window.renderFrame = (f) => { if (Q.get('tala')) M.tala(); else if (Q.get('dry')) M.tuyo(); else M.frame(f); return true; }; window.TOTAL = M.TOTAL; window.KT = M; window.ready = true;
