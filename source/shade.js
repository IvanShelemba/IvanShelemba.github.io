import './site.js';
import { makeTheme, mapColor } from './theme.mjs';
import { parseColor, toCss } from './color.mjs';
// The example page, repainted by the extension's own colour code.
const page = document.querySelector('.pg.live'), form = document.querySelector('.ctrl'), range = [...form.querySelectorAll('input[type=range]')];
const light = { card: '#fffdf9', ink: '#2a2622', line: '#ddd5c8', sky: '#f2c39a', sun: '#fff3da', hill: '#6d93a5', hill2: '#41687c', sea: '#2f5b73', tower: '#fffaf0', red: '#c0553a', bar: '#d8cfc0', acc: '#94561f' };
const dark = { sky: '#4b3226', sun: '#e9d6b2', hill: '#2f4b58', hill2: '#213743', sea: '#172a35', tower: '#d9d2c4', red: '#a34a34' };
const role = { card: 'bg', ink: 'fg', acc: 'fg', line: 'bd', bar: 'bd' };
function paint() {
  const preset = form.querySelector('[name=palette]:checked').value, s = Object.fromEntries(range.map(r => [r.name, +r.value]));
  const T = preset !== 'original' && makeTheme({ preset, ...s, accent: 'site' }, { bg: light.card, accent: light.acc });
  for (const k in light) page.style.setProperty('--' + k, !T ? light[k] : role[k] ? toCss(mapColor(parseColor(light[k]), role[k], T)) : dark[k]);
  for (const r of range) form.querySelector(`output[for=${r.id}]`).textContent = r.value + '%';
}
form.addEventListener('input', e => {
  if (e.target.type === 'range' && form.querySelector('[value=original]').checked) form.querySelector('[value=graphite]').checked = true;
  paint();
});
form.addEventListener('submit', e => e.preventDefault());
paint();
