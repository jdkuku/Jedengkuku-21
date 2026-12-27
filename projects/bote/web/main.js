import { THREE, scene, camera, render, setGrade, setDof, Q, rescan, W, H, faceTint, renderer } from './gfx.js';
const mode = Q.get('mode') || 'story';
const M = await import({ sheet: './sheet.js', thumb: './thumb.js' }[mode] || './story.js');
window.renderFrame = (f) => { M.frame(f); return true; }; window.TOTAL = M.TOTAL; window.ready = true;
