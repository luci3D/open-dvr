"""Turn a pixel-art logo into silkscreen polygons, one rectangle per block of pixels (needs Pillow).

    python pixel_logo.py ../../art/tracewinder-logo.png logo.json --height 12

For hard-edged pixel art this is exact, where vectorize.py (for drawn logos) would round
it off. Light pixels are the logo. Rows of pixels are merged into runs, and identical runs
on neighbouring rows into one rectangle, so the rectangles never overlap. Output is in mm,
centred on the logo, y down, in the same format place_logo.py reads.
"""
import argparse
import json

from PIL import Image


def rectangles(img):
    w, h = img.size
    px = img.convert('L').load()
    runs = []                                   # (x0, x1, y) for each row's runs of light pixels
    for y in range(h):
        x = 0
        while x < w:
            if px[x, y] > 128:
                x0 = x
                while x < w and px[x, y] > 128:
                    x += 1
                runs.append((x0, x, y))
            x += 1
    open_, done = {}, []                        # merge identical runs on consecutive rows
    for x0, x1, y in runs:
        r = open_.pop((x0, x1), None)
        if r and r[3] == y:
            r[3] = y + 1
        else:
            if r:
                done.append(r)
            r = [x0, y, x1, y + 1]
        open_[(x0, x1)] = r
    return done + list(open_.values())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('image')
    ap.add_argument('out')
    ap.add_argument('--height', type=float, default=12.0, help='logo height in mm')
    a = ap.parse_args()
    img = Image.open(a.image)
    w, h = img.size
    mm = a.height / h
    outer = [[[round((x - w / 2) * mm, 4), round((y - h / 2) * mm, 4)] for x, y in
              ((x0, y0), (x1, y0), (x1, y1), (x0, y1))] for x0, y0, x1, y1 in rectangles(img)]
    json.dump({'height_mm': a.height, 'width_mm': round(w * mm, 3), 'outer': outer, 'holes': []},
              open(a.out, 'w'), indent=0)
    print('%.2f x %.2f mm, %.3f mm a pixel, %d rectangles' % (w * mm, h * mm, mm, len(outer)))


if __name__ == '__main__':
    main()
