"""Before and after close-ups of the ink fix: ink_sheet.py writes Ink-before-after.png"""
from PIL import Image, ImageDraw

from front import OUT, font, load


def fixed(f):
    p = OUT / f'frames-inkfix/{f:03d}.png'
    if not p.exists():
        return load(f)
    image = load(f, ('art',)).convert('RGBA')
    image.alpha_composite(Image.open(p))
    return image.convert('RGB')


if __name__ == '__main__':
    groups = [((150, 380, 260, 440), (129, 130, 131, 144, 145, 146)), ((410, 350, 520, 410), (230, 234, 236, 240, 245, 251)), ((250, 395, 360, 455), (108, 110, 113, 116, 119, 120))]
    W, H = 310, 169
    page = Image.new('RGB', (6 * W, 6 * H + 20), (22, 26, 33))
    for g, (box, frames) in enumerate(groups):
        for k, f in enumerate(frames):
            for r, picture in enumerate((load(f), fixed(f))):
                at = (k * W, g * (2 * H + 10) + r * H)
                page.paste(picture.crop(box).resize((W - 3, H - 3), Image.Resampling.LANCZOS), at)
                ImageDraw.Draw(page).text((at[0] + 5, at[1]), f'{f} ' + ('after' if r else 'before'), fill='white', font=font, stroke_width=2, stroke_fill='black')
    page.save(OUT / 'Ink-before-after.png')
