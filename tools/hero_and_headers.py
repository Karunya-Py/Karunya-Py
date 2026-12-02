"""Build the profile README art: hero and section headers. Text is converted to paths."""
import base64, io, sys
from pathlib import Path
from PIL import Image, ImageEnhance
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

PHOTO = Path(sys.argv[1])
OUT = Path(sys.argv[2]); OUT.mkdir(parents=True, exist_ok=True)
FONTS = "C:/Windows/Fonts/"
SERIF_I = TTFont(FONTS + "palai.ttf")
SERIF = TTFont(FONTS + "pala.ttf")
MONO = TTFont(FONTS + "consola.ttf")

CREAM = "#FFF3E6"


def text_path(font, text, size, x, y, tracking=0.0, anchor="start"):
    """Return (svg path d, width) for text set at baseline y."""
    gs = font.getGlyphSet(); cmap = font.getBestCmap(); hmtx = font["hmtx"]
    s = size / font["head"].unitsPerEm
    names = [cmap.get(ord(c), ".notdef") for c in text]
    adv = [hmtx[n][0] * s + tracking for n in names]
    width = sum(adv) - (tracking if names else 0)
    if anchor == "middle": x -= width / 2
    elif anchor == "end": x -= width
    parts, cx = [], x
    for n, a in zip(names, adv):
        pen = SVGPathPen(gs)
        gs[n].draw(TransformPen(pen, (s, 0, 0, -s, cx, y)))
        d = pen.getCommands()
        if d: parts.append(d)
        cx += a
    return " ".join(parts), width


def jpeg_b64(img, q=82):
    buf = io.BytesIO(); img.convert("RGB").save(buf, "JPEG", quality=q, optimize=True, progressive=True)
    return base64.b64encode(buf.getvalue()).decode()


def grade(img, bright=0.8, contrast=1.08, color=1.05):
    img = ImageEnhance.Brightness(img).enhance(bright)
    img = ImageEnhance.Contrast(img).enhance(contrast)
    return ImageEnhance.Color(img).enhance(color)


src = Image.open(PHOTO)
W = 1280

# ---------------------------------------------------------------- hero
H = 640
scale = 1600 / src.width
big = src.resize((1600, round(src.height * scale)), Image.LANCZOS)
SHORE_FRAC = float(sys.argv[3]) if len(sys.argv) > 3 else 0.528   # waterline as a fraction of photo height
img_h = big.height * W / 1600                                    # displayed height at 1280 wide
SHORE = 330                                                       # where the waterline lands in the hero
img_y = SHORE - SHORE_FRAC * img_h
hero_b64 = jpeg_b64(grade(big))

name_d, name_w = text_path(SERIF_I, "Karunya Muddana", 132, W / 2, SHORE - 6, tracking=-1.5, anchor="middle")
hero = f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Karunya Muddana. AI engineer. Every answer carries its source.">
<style>
  .breathe {{ animation: breathe 7s ease-in-out infinite; }}
  @keyframes breathe {{ 0%,100% {{ opacity:.42 }} 50% {{ opacity:.28 }} }}
  @media (prefers-reduced-motion: reduce) {{
    .ripple {{ filter: none }} .breathe {{ animation: none }}
  }}
</style>
<defs>
  <clipPath id="frame"><rect width="{W}" height="{H}" rx="18"/></clipPath>
  <clipPath id="water"><rect y="{SHORE}" width="{W}" height="{H - SHORE}"/></clipPath>
  <filter id="ripple" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency="0.0025 0.09" numOctaves="2" seed="7" result="n">
      <animate attributeName="baseFrequency" dur="14s" values="0.0025 0.09;0.0035 0.11;0.0025 0.09" repeatCount="indefinite"/>
    </feTurbulence>
    <feDisplacementMap in="SourceGraphic" in2="n" scale="9" xChannelSelector="R" yChannelSelector="G"/>
  </filter>
  <filter id="rippleText" x="-5%" y="-20%" width="110%" height="140%">
    <feTurbulence type="fractalNoise" baseFrequency="0.002 0.06" numOctaves="1" seed="3" result="n">
      <animate attributeName="baseFrequency" dur="9s" values="0.002 0.06;0.003 0.075;0.002 0.06" repeatCount="indefinite"/>
    </feTurbulence>
    <feDisplacementMap in="SourceGraphic" in2="n" scale="7" xChannelSelector="R" yChannelSelector="G"/>
    <feGaussianBlur stdDeviation="0.8"/>
  </filter>
  <filter id="glow" x="-10%" y="-40%" width="120%" height="180%">
    <feGaussianBlur in="SourceAlpha" stdDeviation="14"/>
    <feColorMatrix values="0 0 0 0 0.05  0 0 0 0 0.06  0 0 0 0 0.12  0 0 0 .55 0"/>
    <feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <linearGradient id="shade" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#141826" stop-opacity=".55"/>
    <stop offset=".3" stop-color="#141826" stop-opacity=".05"/>
    <stop offset=".52" stop-color="#141826" stop-opacity=".25"/>
    <stop offset="1" stop-color="#0E1220" stop-opacity=".72"/>
  </linearGradient>
  <linearGradient id="fadeDown" x1="0" y1="{SHORE}" x2="0" y2="{SHORE + 150}" gradientUnits="userSpaceOnUse">
    <stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>
  </linearGradient>
  <mask id="reflMask"><rect y="{SHORE}" width="{W}" height="170" fill="url(#fadeDown)"/></mask>
  <image id="photo" x="0" y="{img_y:.1f}" width="{W}" height="{img_h:.1f}" preserveAspectRatio="none" xlink:href="data:image/jpeg;base64,{hero_b64}"/>
</defs>
<g clip-path="url(#frame)">
  <use xlink:href="#photo"/>
  <g clip-path="url(#water)"><use xlink:href="#photo" class="ripple" filter="url(#ripple)"/></g>
  <rect width="{W}" height="{H}" fill="url(#shade)"/>

  <path d="{name_d}" fill="{CREAM}" filter="url(#glow)"/>
  <g mask="url(#reflMask)"><g class="breathe">
    <path d="{name_d}" fill="{CREAM}" class="ripple" filter="url(#rippleText)" transform="translate(0 {2 * SHORE - 12}) scale(1 -1)"/>
  </g></g>
</g>
</svg>'''
(OUT / "hero.svg").write_text(hero, encoding="utf-8")

# ---------------------------------------------------------------- section headers
THEMES = {"dark": dict(title="#E6EDF3", rule="#3D444D"), "light": dict(title="#1F2328", rule="#D1D9E0")}
CH_H = 96
for slug, title in [("about", "About"), ("projects", "Projects"), ("open-source", "Open source"), ("toolkit", "Toolkit")]:
    t_d, _ = text_path(SERIF, title, 44, 0, 58, tracking=-0.4)
    for theme, c in THEMES.items():
        svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {CH_H}" width="{W}" height="{CH_H}" role="img" aria-label="{title}">
<path d="{t_d}" fill="{c['title']}"/><rect y="{CH_H - 16}" width="{W}" height="1" fill="{c['rule']}"/>
</svg>'''
        (OUT / f"h-{slug}-{theme}.svg").write_text(svg, encoding="utf-8")

for f in sorted(OUT.glob("*.svg")):
    print(f.name, round(f.stat().st_size / 1024), "KB")
