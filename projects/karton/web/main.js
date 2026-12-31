import './gfx.js'; import { Q } from './gfx.js';
const M = await import({ sheet: './kt_sheet.js', look: './kt_look.js', story: './kt_kilos.js', dyip: './kt_dyiptest.js', mundo: './kt_mundo.js', lakbay: './kt_lakbay.js', bigat: './kt_bigat.js' }[Q.get('mode') || 'story']);
await document.fonts.load('20px Lilita'); window.renderFrame = (f) => { M.frame(f); return true; }; window.TOTAL = M.TOTAL; window.KT = M; window.ready = true;
