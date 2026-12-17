"""Generate PWA PNG icons (192x192 and 512x512) for Bubble Pop."""
from PIL import Image, ImageDraw, ImageFont

S = 512


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def radial(size, c1, c2, cx=0.4, cy=0.35):
    small = 64
    img = Image.new("RGB", (small, small))
    px = img.load()
    maxd = ((max(cx, 1 - cx) ** 2 + max(cy, 1 - cy) ** 2) ** 0.5)
    for y in range(small):
        for x in range(small):
            d = (((x / small - cx) ** 2 + (y / small - cy) ** 2) ** 0.5) / maxd
            px[x, y] = lerp(c1, c2, min(1, d))
    return img.resize((size, size), Image.BILINEAR)


def main():
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)

    # Rounded background with gradient
    bg = radial(S, (255, 225, 93), (255, 159, 69))
    mask = Image.new("L", (S, S), 0)
    ImageDraw.Draw(mask).rounded_rectangle([16, 16, 496, 496], radius=80, fill=255)
    img.paste(bg, (0, 0), mask)

    # Thick border
    d.rounded_rectangle([16, 16, 496, 496], radius=80, outline=(26, 26, 26, 255), width=20)

    def bubble(cx, cy, r, c1, c2):
        bimg = radial(S, c1, c2, cx / S, cy / S)
        bm = Image.new("L", (S, S), 0)
        ImageDraw.Draw(bm).ellipse([cx - r, cy - r, cx + r, cy + r], fill=255)
        img.paste(bimg, (0, 0), bm)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(26, 26, 26, 255), width=10)
        d.ellipse(
            [cx - r * 0.55, cy - r * 0.6, cx - r * 0.15, cy - r * 0.35],
            fill=(255, 255, 255, 190),
        )

    bubble(170, 190, 80, (255, 107, 181), (185, 131, 255))
    bubble(340, 230, 70, (77, 168, 255), (126, 217, 87))
    bubble(256, 360, 55, (255, 160, 160), (255, 107, 107))

    # POP! label
    try:
        font = ImageFont.truetype("arialbd.ttf", 60)
    except Exception:
        font = ImageFont.load_default()
    d.text((256, 444), "POP!", font=font, anchor="mm", fill=(26, 26, 26, 255))

    for size in (192, 512):
        out = img.resize((size, size), Image.LANCZOS)
        flat = Image.new("RGB", (size, size), (255, 225, 93))
        flat.paste(out, (0, 0), out)
        flat.save(f"public/assets/icons/icon-{size}.png", optimize=True)
        print(f"wrote public/assets/icons/icon-{size}.png")


if __name__ == "__main__":
    main()
