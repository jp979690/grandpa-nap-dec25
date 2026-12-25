#!/usr/bin/env python3
"""One Image: Grandpa Napping Through His Own Birthday Surprise

Grandpa asleep in his chair while family freezes mid-surprise with cake and balloons.
Original flat illustration drawn with Pillow shapes.
"""
import math, os, random
from PIL import Image, ImageDraw

W = H = 1024
random.seed(20261225)

def save(img):
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    img.save(os.path.join(out, "entry.png"))


def person(d, cx, cy, s, skin, shirt, hat, arm_up=True):
    d.polygon([(cx - 0.16*s, cy - 1.28*s), (cx + 0.16*s, cy - 1.28*s),
               (cx, cy - 1.78*s)], fill=hat)                   # party hat
    d.ellipse([cx - 0.09*s, cy - 1.86*s, cx + 0.09*s, cy - 1.68*s], fill=(255, 255, 255))
    d.ellipse([cx - 0.3*s, cy - 1.3*s, cx + 0.3*s, cy - 0.72*s], fill=skin)
    for sx in (-1, 1):
        d.ellipse([cx + sx*0.14*s - 6, cy - 1.08*s, cx + sx*0.14*s + 6, cy - 0.96*s],
                  fill=(40, 32, 28))
    d.arc([cx - 0.14*s, cy - 1.0*s, cx + 0.14*s, cy - 0.78*s], 15, 165,
          fill=(40, 32, 28), width=5)
    d.rounded_rectangle([cx - 0.42*s, cy - 0.7*s, cx + 0.42*s, cy + 0.55*s], 30, fill=shirt)
    for sx in (-1, 1):
        y2 = cy - 1.05*s if arm_up else cy + 0.1*s
        d.line([cx + sx*0.4*s, cy - 0.55*s, cx + sx*0.78*s, y2], fill=shirt, width=int(0.2*s))
        d.ellipse([cx + sx*0.78*s - 16, y2 - 16, cx + sx*0.78*s + 16, y2 + 16], fill=skin)

def main():
    img = Image.new("RGB", (W, H), (250, 240, 220))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 780, W, H], fill=(198, 164, 124))
    # bunting + balloons
    cols = [(226, 90, 90), (250, 190, 70), (90, 170, 220), (120, 200, 130), (240, 140, 190)]
    for row, y0 in enumerate((40, 130)):
        d.arc([-100, y0 - 160, W + 100, y0 + 220], 15, 165, fill=(150, 130, 110), width=4)
        for i in range(11):
            x = 40 + i * 94
            y = y0 + 66 * math.sin(math.pi * i / 10)
            d.polygon([(x, y), (x + 56, y), (x + 28, y + 72)], fill=cols[(i + row) % 5])
    for (x, y, c) in [(96, 300, cols[0]), (160, 240, cols[2]), (928, 300, cols[1]),
                      (864, 232, cols[4]), (512, 196, cols[3])]:
        d.ellipse([x - 52, y - 66, x + 52, y + 66], fill=c)
        d.line([x, y + 66, x + 14, y + 190], fill=(150, 130, 110), width=3)
    for _ in range(160):                                       # confetti
        x, y = random.uniform(0, W), random.uniform(120, 760)
        d.rectangle([x, y, x + 12, y + 5], fill=random.choice(cols))
    # family frozen mid-surprise
    person(d, 196, 640, 190, (244, 196, 160), (90, 170, 220), cols[0])
    person(d, 828, 640, 190, (222, 168, 128), (240, 140, 190), cols[1])
    person(d, 330, 700, 140, (244, 196, 160), (120, 200, 130), cols[2])
    person(d, 694, 700, 140, (200, 148, 108), (250, 190, 70), cols[3], arm_up=False)
    # cake held out front
    d.rounded_rectangle([636, 640, 792, 716], 14, fill=(255, 246, 232))
    d.rectangle([636, 640, 792, 668], fill=(240, 150, 175))
    d.rounded_rectangle([660, 584, 768, 644], 12, fill=(255, 246, 232))
    d.rectangle([660, 584, 768, 606], fill=(150, 200, 240))
    for x in (686, 714, 742):
        d.line([x, 584, x, 552], fill=(240, 240, 240), width=7)
        d.ellipse([x - 8, 528, x + 8, 554], fill=(255, 176, 60))
    # grandpa asleep in armchair, centre
    d.rounded_rectangle([392, 470, 632, 880], 70, fill=(146, 96, 84))
    d.rounded_rectangle([362, 640, 452, 880], 40, fill=(128, 82, 72))
    d.rounded_rectangle([572, 640, 662, 880], 40, fill=(128, 82, 72))
    skin = (238, 188, 152)
    d.ellipse([442, 470, 582, 622], fill=skin)                 # head, tilted in sleep
    d.arc([442, 452, 582, 560], 180, 360, fill=(232, 232, 232), width=26)  # white hair
    d.polygon([(478, 462), (546, 462), (512, 372)], fill=cols[0])          # party hat
    d.ellipse([496, 352, 528, 384], fill=(255, 255, 255))
    for sx in (-1, 1):                                        # closed eyes, glasses
        cx = 512 + sx * 40
        d.arc([cx - 22, 532, cx + 22, 556], 10, 170, fill=(60, 48, 40), width=5)
        d.ellipse([cx - 30, 518, cx + 30, 570], outline=(90, 80, 70), width=4)
    d.arc([492, 566, 532, 600], 20, 160, fill=(150, 96, 80), width=5)
    d.rounded_rectangle([432, 606, 592, 820], 44, fill=(104, 128, 104))     # cardigan
    d.polygon([(492, 612), (532, 612), (512, 700)], fill=(250, 246, 236))
    d.ellipse([452, 742, 512, 786], fill=skin)                 # hands folded
    d.ellipse([512, 742, 572, 786], fill=skin)
    d.rectangle([452, 820, 512, 920], fill=(96, 96, 110))
    d.rectangle([512, 820, 572, 920], fill=(96, 96, 110))
    d.ellipse([436, 906, 516, 940], fill=(70, 58, 50))
    d.ellipse([508, 906, 588, 940], fill=(70, 58, 50))
    for i, (x, y, s) in enumerate([(620, 440, 44), (672, 384, 60), (736, 316, 80)]):
        d.line([x, y, x + s, y], fill=(120, 140, 180), width=8)            # Zzz
        d.line([x + s, y, x, y + s], fill=(120, 140, 180), width=8)
        d.line([x, y + s, x + s, y + s], fill=(120, 140, 180), width=8)
    save(img)

if __name__ == "__main__":
    main()

# Revision 2026-12-25: re-ran locally, output verified.
