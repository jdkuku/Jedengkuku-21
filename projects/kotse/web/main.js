import './gfx.js'; import { Q } from './gfx.js';
const M = await import({ test: './test.js', group: './group.js', look: './look.js' }[Q.get('mode') || 'test']);
window.renderFrame = (f) => { M.frame(f); return true; }; window.TOTAL = M.TOTAL; window.ready = true;
