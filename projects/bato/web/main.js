import './gfx.js'; import { Q } from './gfx.js';
const M = await import({ sheet: './sheet.js', look: './look.js', look2: './look2.js', story: './story.js', thumb: './thumb.js' }[Q.get('mode') || 'story']);
window.renderFrame = (f) => { M.frame(f); return true; }; window.TOTAL = M.TOTAL; window.ready = true;
