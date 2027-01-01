// entry of a Karton film (flat cut-out people in the realistic world). mode: story = the film, sheet = the film's own cast, thumb = thumbnail, people, poses, faces, hats = reference pictures of the kit
import './gfx.js'; import './bilis.js'; import { Q } from './gfx.js';
const M = await import({ story: './story.js', sheet: './sheet.js', thumb: './thumb.js', look: './look.js', cast: './cast.js', people: './hanay.js', poses: './hanay.js', faces: './hanay.js', hats: './hanay.js' }[Q.get('mode') || 'story']);
await document.fonts.load('20px Lilita'); window.renderFrame = (f) => { if (Q.get('tala')) M.tala(); else if (Q.get('dry')) M.tuyo(); else M.frame(f); return true; };
window.TOTAL = M.TOTAL; window.KT = M; console.log('TOTAL ' + M.TOTAL); window.ready = true;
