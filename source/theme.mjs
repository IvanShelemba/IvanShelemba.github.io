// Builds a dark palette from a site's own colours and maps any colour into it.
import { clamp, fromOklch, lerp, parseColor, toCss, toOklch } from './color.mjs';

/** Below this OKLCH chroma a colour reads as grey and takes the theme's tint instead of its own hue. */
const NEUTRAL = 0.035;
/** Lightness of the dimmest text (placeholders, captions). Raise it for brighter secondary text. */
const MUTED = 0.66;

/**
 * "Quiet luxury" palettes: near-black grounds, soft off-white ink, brand colours kept but muted.
 * Only Warm is visibly warm; Graphite and OLED stay close to neutral, so the warmth slider has room.
 *   bg   – page lightness at depth 0 % → 100 % (the "Background depth" slider)
 *   fg   – body text lightness at softness 0 % → 100 % (the "Contrast softness" slider)
 *   tint – [hue, chroma] of the greys of the page · ink – the same for text
 *   sat  – share of a brand colour's chroma that survives · cap – the most chroma any colour keeps
 *   step – how far raised surfaces (grey panels, cards) stand off the page; near black needs more
 *   site – whether a tinted page (cream, mint…) keeps a whisper of its tint
 *   amber – how strongly the warmth slider acts (Warm is already warm, so it acts less)
 */
export const PRESETS = {
  warm: { bg: [0.25, 0.17], fg: [0.96, 0.84], tint: [55, 0.011], ink: [75, 0.014], sat: 0.58, cap: 0.11, step: 0.02, amber: 0.5 },
  graphite: { bg: [0.23, 0.15], fg: [0.98, 0.86], tint: [80, 0.003], ink: [90, 0.005], sat: 0.64, cap: 0.12, step: 0.02, amber: 1, site: true },
  oled: { bg: [0.13, 0], fg: [0.98, 0.86], tint: [80, 0.002], ink: [90, 0.004], sat: 0.7, cap: 0.13, step: 0.075, amber: 1 },
};

/** Earlier preset names. */
const LEGACY = { dark: 'graphite', contrast: 'oled' };
export const presetId = id => LEGACY[id] ?? (id in PRESETS || id === 'original' ? id : 'graphite');

/** The hue of amber light: warmth pulls the greys toward it. */
const AMBER = 65;
/** Links when neither the user nor the page names an accent: a muted steel blue, still read as a link. */
const LINK = '#7d93ad';

const mixHue = (from, to, t) => from + ((((to - from) % 360) + 540) % 360 - 180) * t;

/**
 * @param settings  user settings
 * @param palette   page analysis ({ bg, accent } as hex) or null before the first analysis
 */
export function makeTheme({ preset, depth = 45, softness = 65, warmth = 0, accent }, palette) {
  const p = PRESETS[presetId(preset)] ?? PRESETS.graphite;
  const w = clamp(warmth / 100) * (p.amber ?? 1);
  const fromSite = accent === 'site';
  const accentHex = fromSite ? palette?.accent : accent;
  const page = p.site && fromSite && palette?.bg && toOklch(parseColor(palette.bg));
  const chosen = p.site && !fromSite && accentHex && toOklch(parseColor(accentHex));

  // A tinted page keeps a whisper of its tint; a chosen accent lends a whisper of its hue;
  // otherwise the palette's own warm neutral.
  let [H, C] = page?.C > 0.012 ? [page.H, clamp(page.C * 0.4, 0.006, 0.016)]
    : chosen?.C > 0.02 ? [chosen.H, 0.009]
    : p.tint;
  let [inkH, inkC] = page?.C > 0.012 ? [page.H, Math.min(C, 0.012)] : p.ink;
  if (w) {
    H = mixHue(H, AMBER, w * 0.6);
    C += 0.004 * w;
    inkH = mixHue(inkH, AMBER + 15, w * 0.5);
    inkC += 0.005 * w;
  }

  const theme = {
    bg: { L: lerp(...p.bg, clamp(depth / 100)), C, H },
    fg: { L: lerp(...p.fg, clamp(softness / 100)), C: inkC, H: inkH },
    sat: p.sat,
    cap: p.cap,
    step: p.step,
    // A gentle night-light filter on every mapped colour: less blue, a touch less green.
    filter: w ? [1, 1 - 0.04 * w, 1 - 0.2 * w] : null,
  };
  const css = (color, type) => toCss(mapColor(parseColor(color), type, theme));
  theme.css = {
    bg: css('#fff', 'bg'),
    surface: css('#eef0f3', 'bg'),
    border: css('#d9dce1', 'bd'),
    fg: css('#1f2328', 'fg'),
    muted: css('#6b7280', 'fg'),
    link: css(accentHex || LINK, 'fg'),
  };
  theme.key = JSON.stringify([theme.bg, theme.fg, theme.sat, theme.cap, theme.step, theme.filter, theme.css.link]);
  return theme;
}

/**
 * Maps a colour by the role it plays:
 *   bg – backgrounds and gradients · fg – text and icons · bd – borders · sh – shadows.
 * Lightness is remapped while hue survives, so brand colours stay recognisable.
 */
export function mapColor(c, type, T) {
  const m = mapRole(c, type, T);
  const f = T.filter;
  return f && m !== c ? { r: m.r * f[0], g: m.g * f[1], b: m.b * f[2], a: m.a } : m;
}

function mapRole(c, type, T) {
  if (!c.a) return c;
  const o = toOklch(c), neutral = o.C < (o.L > 0.9 ? NEUTRAL / 2 : NEUTRAL); // pastels carry little chroma
  // gl – a glyph painted with a background (masked icons, rating stars): dark or coloured glyphs
  // light up like text, while a pale grey one (an empty star) stays de-emphasised like a hairline.
  if (type === 'gl') type = neutral && o.L > 0.6 ? 'bd' : 'fg';
  // Brand colours stay recognisable but never neon; big coloured surfaces are muted the most.
  const paint = (L, tint, boost = 1) =>
    fromOklch(neutral ? { L, C: tint.C, H: tint.H } : { L, C: Math.min(o.C * T.sat * boost, T.cap ?? 1), H: o.H }, c.a);
  const b = T.bg.L, f = T.fg.L;
  // The lift of a raised surface: eases in from white, so gradients to white stay smooth.
  const rise = (T.step ?? 0) * clamp((1 - o.L) / 0.04);

  if (neutral && c.a < 1 && (type === 'bg' || type === 'bd')) {
    // Faint grey overlays (hover tints, hairlines) keep their role by flipping: black 5 % → white 5 %.
    if (c.a <= 0.2 || (type === 'bd' && c.a < 0.4)) return paint(1 - o.L, T.fg);
    // Denser dark or mid-grey layers are scrims behind dialogs: they must dim, never fog.
    // On a dark page the same opacity barely shows, so it is made a little denser.
    if (type === 'bg' && o.L <= 0.65) return { r: 0, g: 0, b: 0, a: c.a + (1 - c.a) * 0.3 };
  }

  switch (type) {
    case 'sh':
      if (o.L < 0.4) return c; // dark shadows already work on dark pages
    // falls through
    case 'bg':
      // White → page background · mid tones → raised surfaces · dark blocks (headers, footers) stay dark.
      // Surfaces rise in small, even steps, so cards read as layers of the same material.
      // Pastels get extra chroma: a light blue panel should still read as blue once it is dark.
      return paint(o.L >= 0.55 ? b + (1 - o.L) * 0.5 + rise : lerp(b * 0.72, b + 0.22 + rise, o.L / 0.55), T.bg,
        o.L > 0.85 ? 1.6 : 0.8);
    case 'bd':
      // Hairlines sit just above the surfaces they divide.
      return paint(neutral ? lerp(b + 0.3, b + 0.08, o.L) + rise * 1.2 : clamp(o.L, b + 0.2, b + 0.36), { ...T.bg, C: T.bg.C * 1.5 });
    case 'fg': {
      // Dark text → soft ivory text · light text (already on dark blocks) stays light.
      // The curve is flat near black so body text stays bright and secondary text stays secondary.
      // MUTED is the dimmest text gets: secondary greys stay ≈5.5:1 or better on the page background.
      let L = o.L <= 0.72 ? lerp(f, MUTED, (o.L / 0.72) ** 1.6) : lerp(MUTED, Math.min(f + 0.04, 0.98), (o.L - 0.72) / 0.28);
      if (!neutral) L = Math.max(L, f - 0.12); // links and coloured text must stay readable
      return paint(L, T.fg);
    }
    case 'tx':
      // Pixels of a picture (a texture, a scanned page): one smooth reversed ramp, paper → page
      // background and ink → text colour, so patterns keep their contrast and documents stay legible.
      return paint(b + (f - b) * (1 - clamp(o.L)) ** 1.1, o.L > 0.5 ? T.bg : T.fg);
  }
  return c;
}
