// Colour parsing, OKLCH maths and formatting. Shared by every part of the extension.

export const clamp = (x, lo = 0, hi = 1) => Math.min(hi, Math.max(lo, x));
export const lerp = (a, b, t) => a + (b - a) * t;

export const NAMED_COLORS = new Set(`aliceblue antiquewhite aqua aquamarine azure beige bisque black
  blanchedalmond blue blueviolet brown burlywood cadetblue chartreuse chocolate coral cornflowerblue cornsilk
  crimson cyan darkblue darkcyan darkgoldenrod darkgray darkgreen darkgrey darkkhaki darkmagenta darkolivegreen
  darkorange darkorchid darkred darksalmon darkseagreen darkslateblue darkslategray darkslategrey darkturquoise
  darkviolet deeppink deepskyblue dimgray dimgrey dodgerblue firebrick floralwhite forestgreen fuchsia gainsboro
  ghostwhite gold goldenrod gray green greenyellow grey honeydew hotpink indianred indigo ivory khaki lavender
  lavenderblush lawngreen lemonchiffon lightblue lightcoral lightcyan lightgoldenrodyellow lightgray lightgreen
  lightgrey lightpink lightsalmon lightseagreen lightskyblue lightslategray lightslategrey lightsteelblue
  lightyellow lime limegreen linen magenta maroon mediumaquamarine mediumblue mediumorchid mediumpurple
  mediumseagreen mediumslateblue mediumspringgreen mediumturquoise mediumvioletred midnightblue mintcream
  mistyrose moccasin navajowhite navy oldlace olive olivedrab orange orangered orchid palegoldenrod palegreen
  paleturquoise palevioletred papayawhip peachpuff peru pink plum powderblue purple rebeccapurple red rosybrown
  royalblue saddlebrown salmon sandybrown seagreen seashell sienna silver skyblue slateblue slategray slategrey
  snow springgreen steelblue tan teal thistle tomato turquoise violet wheat white whitesmoke yellow
  yellowgreen`.split(/\s+/));

// ── Parsing ────────────────────────────────────────────────────────────────

const parsed = new Map();
let ctx;

/** Any CSS colour → { r, g, b, a } (channels 0–255, alpha 0–1), or null. */
export function parseColor(input) {
  const s = input.trim().toLowerCase();
  if (parsed.has(s)) return parsed.get(s);
  const color = parseHex(s) ?? parseRgb(s) ?? parseHsl(s) ?? parseNative(s);
  if (parsed.size > 5000) parsed.clear();
  parsed.set(s, color);
  return color;
}

function parseHex(s) {
  if (!/^#(?:[\da-f]{3,4}|[\da-f]{6}|[\da-f]{8})$/.test(s)) return;
  const hex = s.length < 6 ? [...s.slice(1)].map(d => d + d).join('') : s.slice(1);
  const [r, g, b, a = 255] = hex.match(/../g).map(x => parseInt(x, 16));
  return { r, g, b, a: a / 255 };
}

function parseRgb(s) {
  const parts = /^rgba?\(([^()]+)\)$/.exec(s)?.[1].split(/\s*[,/]\s*|\s+/);
  if (parts?.length !== 3 && parts?.length !== 4) return;
  const num = (v, max) => v.endsWith('%') ? parseFloat(v) * max / 100 : +v;
  const [r, g, b] = parts.slice(0, 3).map(v => clamp(num(v, 255), 0, 255));
  const a = parts[3] ? clamp(num(parts[3], 1)) : 1;
  return [r, g, b, a].some(Number.isNaN) ? undefined : { r, g, b, a };
}

function parseHsl(s) {
  const p = /^hsla?\(\s*(-?[\d.]+)(?:deg)?[\s,]+([\d.]+)%[\s,]+([\d.]+)%\s*(?:[,/]\s*([\d.]+)(%?))?\s*\)$/.exec(s);
  if (!p) return;
  const [h, sat, l] = [+p[1], p[2] / 100, p[3] / 100];
  const k = n => (n + h / 30) % 12;
  const f = n => 255 * (l - sat * Math.min(l, 1 - l) * Math.max(-1, Math.min(k(n) - 3, 9 - k(n), 1)));
  const a = p[4] === undefined ? 1 : clamp(p[5] ? p[4] / 100 : +p[4]);
  return { r: f(0), g: f(8), b: f(4), a };
}

/** Everything else (oklch, lab, color(), named…) is left to the browser's own parser. */
function parseNative(s) {
  if (!/[(#]/.test(s) && !NAMED_COLORS.has(s)) return null;
  if (typeof OffscreenCanvas === 'undefined' || (globalThis.CSS && !CSS.supports('color', s))) return null;
  ctx ??= new OffscreenCanvas(1, 1).getContext('2d', { willReadFrequently: true });
  ctx.clearRect(0, 0, 1, 1);
  ctx.fillStyle = '#0000';
  ctx.fillStyle = s;
  ctx.fillRect(0, 0, 1, 1);
  const [r, g, b, a] = ctx.getImageData(0, 0, 1, 1).data;
  return { r, g, b, a: a / 255 };
}

// ── OKLCH ──────────────────────────────────────────────────────────────────

const linear = c => (c /= 255) <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4;
// Whole 0–255 channels (every pixel, every computed style) come from a table: no pow() per call.
const LINEAR = Float64Array.from({ length: 256 }, (_, i) => linear(i));
const toLinear = c => (c & 255) === c ? LINEAR[c] : linear(c);
const toGamma = c => 255 * (c <= 0.0031308 ? 12.92 * c : 1.055 * c ** (1 / 2.4) - 0.055);

export function toOklch({ r, g, b }) {
  const lr = toLinear(r), lg = toLinear(g), lb = toLinear(b);
  const l = Math.cbrt(0.4122214708 * lr + 0.5363325363 * lg + 0.0514459929 * lb);
  const m = Math.cbrt(0.2119034982 * lr + 0.6806995451 * lg + 0.1073969566 * lb);
  const s = Math.cbrt(0.0883024619 * lr + 0.2817188376 * lg + 0.6299787005 * lb);
  const A = 1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s;
  const B = 0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s;
  return {
    L: 0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s,
    C: Math.hypot(A, B),
    H: (Math.atan2(B, A) * 180 / Math.PI + 360) % 360,
  };
}

// Scratch output of oklabToLinear: the gamut search probes up to 13 times per colour, and the
// picture palette maps 32 768 colours per theme, so no array is allocated per probe.
const lin = new Float64Array(3);

function oklabToLinear(L, A, B) {
  const l = (L + 0.3963377774 * A + 0.2158037573 * B) ** 3;
  const m = (L - 0.1055613458 * A - 0.0638541728 * B) ** 3;
  const s = (L - 0.0894841775 * A - 1.2914855480 * B) ** 3;
  lin[0] = 4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s;
  lin[1] = -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s;
  lin[2] = -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s;
  return lin;
}

const inRange = v => v >= -1e-4 && v <= 1 + 1e-4;
const fits = rgb => inRange(rgb[0]) && inRange(rgb[1]) && inRange(rgb[2]);
const channel = v => Math.round(clamp(toGamma(clamp(v)), 0, 255));

/** OKLCH → sRGB. Out-of-gamut colours lose chroma, never lightness or hue. */
export function fromOklch({ L, C, H }, a = 1) {
  L = clamp(L);
  const h = H * Math.PI / 180, cos = Math.cos(h), sin = Math.sin(h);
  const at = c => oklabToLinear(L, c * cos, c * sin);
  let rgb = at(C);
  if (!fits(rgb)) {
    let lo = 0, hi = C;
    for (let i = 0; i < 12; i++) {
      const mid = (lo + hi) / 2;
      fits(at(mid)) ? lo = mid : hi = mid;
    }
    rgb = at(lo);
  }
  return { r: channel(rgb[0]), g: channel(rgb[1]), b: channel(rgb[2]), a };
}

// ── Helpers ────────────────────────────────────────────────────────────────

const round = (x, precision = 1) => Math.round(x * precision) / precision;

export const toCss = ({ r, g, b, a = 1 }) =>
  `rgb(${round(r)} ${round(g)} ${round(b)}${a < 1 ? ` / ${round(a, 1000)}` : ''})`;

export const toHex = ({ r, g, b }) =>
  `#${[r, g, b].map(v => Math.round(v).toString(16).padStart(2, '0')).join('')}`;

/** WCAG relative luminance. */
export const luminanceOf = (r, g, b) => 0.2126 * toLinear(r) + 0.7152 * toLinear(g) + 0.0722 * toLinear(b);
export const luminance = ({ r, g, b }) => luminanceOf(r, g, b);

/** Composite `top` over `bottom` (source-over). */
export function over(top, bottom) {
  const a = top.a + bottom.a * (1 - top.a);
  const mix = k => a && (top[k] * top.a + bottom[k] * bottom.a * (1 - top.a)) / a;
  return { r: mix('r'), g: mix('g'), b: mix('b'), a };
}

export function toHsl({ r, g, b }) {
  [r, g, b] = [r / 255, g / 255, b / 255];
  const max = Math.max(r, g, b), min = Math.min(r, g, b), d = max - min, l = (max + min) / 2;
  const h = !d ? 0 : max === r ? ((g - b) / d + 6) % 6 : max === g ? (b - r) / d + 2 : (r - g) / d + 4;
  return { h: round(h * 60, 10), s: round(d && d / (1 - Math.abs(2 * l - 1)) * 100, 10), l: round(l * 100, 10) };
}
