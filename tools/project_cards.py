"""agent-platform: particle-wave photo. protein: myoglobin in the sky between pines."""
import base64, io, sys
from pathlib import Path
from PIL import Image, ImageEnhance, ImageFilter, ImageOps

DL, MYO, OUT = (Path(a) for a in sys.argv[1:4])
W, H = 1380, 966


def to_svg(img, name, label):
    buf = io.BytesIO(); img.save(buf, "JPEG", quality=84, optimize=True, progressive=True)
    b64 = base64.b64encode(buf.getvalue()).decode()
    (OUT / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" '
        f'width="{W}" height="{H}" role="img" aria-label="{label}"><defs><clipPath id="c"><rect width="{W}" height="{H}" rx="20"/>'
        f'</clipPath></defs><image clip-path="url(#c)" width="{W}" height="{H}" xlink:href="data:image/jpeg;base64,{b64}"/></svg>',
        encoding="utf-8")
    print(name)


# agent-platform
wave = Image.open(DL / "jonakoh-_-qY-XlCf9Zs4-unsplash.jpg").convert("RGB")
wave = ImageOps.fit(wave, (W, H), Image.LANCZOS, centering=(0.62, 0.62))
to_svg(wave, "card-agent-platform-v3.svg", "Glowing particles forming a wave")

# protein
sky = Image.open(DL / "martin-katler-ul5T37gndx4-unsplash.jpg").convert("RGB")
sky = ImageOps.fit(sky, (W, H), Image.LANCZOS, centering=(0.5, 0.42))
myo = Image.open(MYO).convert("RGBA"); myo = myo.crop(myo.getbbox())
r, g, b, a = myo.split()
a = a.point(lambda v: int(255 * (v / 255) ** 0.45))
myo = Image.merge("RGBA", (*ImageEnhance.Color(Image.merge("RGB", (r, g, b))).enhance(1.15).split(), a))
h = round(H * 0.62); myo = myo.resize((round(myo.width * h / myo.height), h), Image.LANCZOS)
x, y = round(W * 0.5 - myo.width / 2), round(H * 0.36 - myo.height / 2)
shadow = Image.new("L", (W, H), 0)
shadow.paste(a.resize(myo.size).point(lambda v: 255 if v > 30 else 0), (x + 10, y + 18))
shadow = shadow.filter(ImageFilter.GaussianBlur(22)).point(lambda v: int(v * 0.35))
sky = Image.composite(Image.new("RGB", (W, H), (10, 20, 35)), sky, shadow)
sky.paste(myo, (x, y), myo)
to_svg(sky, "card-protein-v3.svg", "Myoglobin ribbon model in the sky between pine trees")
