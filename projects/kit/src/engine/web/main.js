// entry: loads the module for this mode. story = the film, thumb = thumbnail, sheet = the film's own cast pictures, look = the film's own tests; people, poses, faces = reference pictures of the kit
import './gfx.js'; import { Q } from './gfx.js';
const M = await import({ sheet: './sheet.js', look: './look.js', story: './story.js', thumb: './thumb.js', people: './lineup.js', poses: './lineup.js', faces: './lineup.js' }[Q.get('mode') || 'story']);
window.renderFrame = (f) => { M.frame(f); return true; }; window.TOTAL = M.TOTAL; console.log('TOTAL ' + M.TOTAL); window.ready = true;
