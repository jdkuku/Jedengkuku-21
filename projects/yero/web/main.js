import './gfx.js'; import { Q } from './gfx.js';
const M = await import({ sheet: './sheet.js', thumb: './thumb.js' }[Q.get('mode') || 'story'] || './story.js');
window.renderFrame = (f) => { M.frame(f); return true; }; window.TOTAL = M.TOTAL; window.ready = true;
