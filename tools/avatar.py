"""Avatar: K centred in the circle by its actual ink bounds, darker photo, reflection below."""
import base64, io, sys
from pathlib import Path
from PIL import Image, ImageEnhance
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.transformPen import TransformPen

PHOTO, OUT = Path(sys.argv[1]), Path(sys.argv[2])
S = 1000; C = S / 2
font = TTFont("C:/Windows/Fonts/palai.ttf")
gs, glyph = font.getGlyphSet(), font.getBestCmap()[ord("K")]
scale = 520 / font["head"].unitsPerEm

bp = BoundsPen(gs); gs[glyph].draw(bp)
x0, y0, x1, y1 = (v * scale for v in bp.bounds)          # font units -> px, y up
ink_w, ink_h = x1 - x0, y1 - y0
ox = C - (x0 + ink_w / 2)                                 # put the ink centre on the circle centre
baseline = C + (y0 + ink_h / 2)                           # y flips, so baseline sits below centre
pen = SVGPathPen(gs)
gs[glyph].draw(TransformPen(pen, (scale, 0, 0, -scale, ox, baseline)))
k_d = pen.getCommands()
SHORE = baseline + y0 * -1 if y0 < 0 else baseline       # waterline at the bottom of the ink

src = Image.open(PHOTO)
side, cx = 1800, 2440
shore_src = round(0.528 * src.height)
top = shore_src - round(side * SHORE / S)
photo = src.crop((cx - side // 2, top, cx + side // 2, top + side)).resize((S, S), Image.LANCZOS)
photo = ImageEnhance.Brightness(photo).enhance(0.5)
photo = ImageEnhance.Contrast(photo).enhance(1.05)
buf = io.BytesIO(); photo.convert("RGB").save(buf, "JPEG", quality=92)
b64 = base64.b64encode(buf.getvalue()).decode()

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {S} {S}" width="{S}" height="{S}">
<defs>
  <radialGradient id="v" cx=".5" cy=".5" r=".5"><stop offset=".55" stop-color="#05070d" stop-opacity="0"/><stop offset="1" stop-color="#05070d" stop-opacity=".55"/></radialGradient>
  <filter id="r" x="-10%" y="0" width="120%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency="0.002 0.05" numOctaves="1" seed="3" result="n"/>
    <feDisplacementMap in="SourceGraphic" in2="n" scale="16" xChannelSelector="R" yChannelSelector="G"/>
    <feGaussianBlur stdDeviation="1.4"/>
  </filter>
  <linearGradient id="f" x1="0" y1="{SHORE}" x2="0" y2="{SHORE + 260}" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
  <mask id="m"><rect y="{SHORE}" width="{S}" height="{S - SHORE}" fill="url(#f)"/></mask>
  <filter id="g" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur in="SourceAlpha" stdDeviation="26"/><feColorMatrix values="0 0 0 0 .02 0 0 0 0 .03 0 0 0 0 .06 0 0 0 .6 0"/><feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>
<image width="{S}" height="{S}" xlink:href="data:image/jpeg;base64,{b64}"/>
<rect width="{S}" height="{S}" fill="url(#v)"/>
<g mask="url(#m)" opacity=".34"><path d="{k_d}" fill="#FFF3E6" filter="url(#r)" transform="translate(0 {2 * SHORE}) scale(1 -1)"/></g>
<path d="{k_d}" fill="#FFF3E6" filter="url(#g)"/>
</svg>'''
(OUT / "avatar2.svg").write_text(svg, encoding="utf-8")
print(f"ink {ink_w:.0f}x{ink_h:.0f}, ink centre at ({ox + x0 + ink_w / 2:.1f}, {baseline - (y0 + ink_h / 2):.1f}), shore {SHORE:.1f}")
