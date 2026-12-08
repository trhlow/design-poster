"""Make a static QR code as a fill-only SVG (one rectangle per run of dark modules, so it imports into
Figma or Illustrator as crisp vector shapes) and prove it decodes back to the URL.

Usage:
    python qr_svg.py <url> <out.svg> [--dark #0b2730] [--ecc q]

Needs `segno`; the decode check also needs `zxing-cpp` and `numpy` (skipped with a warning if missing).
Without admin rights: pip install --target <dir> segno zxing-cpp numpy, then set PYTHONPATH=<dir>.
"""
import argparse
import sys

import segno

QUIET = 4  # modules of light margin on every side (ISO 18004)


def build(url: str, dark: str, ecc: str):
    qr = segno.make(url, error=ecc, micro=False)
    matrix = [list(row) for row in qr.matrix]
    n = len(matrix)
    size = n + 2 * QUIET
    runs = []
    for y, row in enumerate(matrix):
        x = 0
        while x < n:
            if row[x]:
                start = x
                while x < n and row[x]:
                    x += 1
                w = x - start
                runs.append(f"M{start + QUIET} {y + QUIET}h{w}v1h-{w}z")
            else:
                x += 1
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size * 10}" height="{size * 10}" '
           f'viewBox="0 0 {size} {size}"><rect width="{size}" height="{size}" fill="#ffffff"/>'
           f'<path fill="{dark}" d="{"".join(runs)}"/></svg>')
    return svg, matrix


def decodes(matrix, url: str):
    try:
        import numpy as np
        import zxingcpp
    except ImportError:
        return None
    n, k = len(matrix), 8
    img = np.full(((n + 2 * QUIET) * k, (n + 2 * QUIET) * k), 255, np.uint8)
    for y, row in enumerate(matrix):
        for x, v in enumerate(row):
            if v:
                img[(y + QUIET) * k:(y + QUIET + 1) * k, (x + QUIET) * k:(x + QUIET + 1) * k] = 0
    found = zxingcpp.read_barcodes(img)
    return bool(found) and found[0].text == url


def main():
    p = argparse.ArgumentParser()
    p.add_argument("url")
    p.add_argument("out")
    p.add_argument("--dark", default="#0b2730")
    p.add_argument("--ecc", default="q", choices=["l", "m", "q", "h"])
    a = p.parse_args()
    svg, matrix = build(a.url, a.dark, a.ecc)
    with open(a.out, "w", encoding="utf-8") as f:
        f.write(svg)
    ok = decodes(matrix, a.url)
    if ok is None:
        print(f"wrote {a.out}; decode check skipped (install zxing-cpp and numpy)")
    elif ok:
        print(f"wrote {a.out}; decodes to {a.url}")
    else:
        print(f"wrote {a.out} but it does NOT decode to {a.url}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
