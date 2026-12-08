# Print spec and sizes

## Paper sizes

Build the design frame at 72 px per inch so 1 px = 1 pt; font sizes then mean the same as in a print program, and the export scale decides the dpi.

| Size | mm | px at 72 dpi (1 px = 1 pt) | px at 150 dpi | px at 300 dpi |
|---|---|---|---|---|
| A0 | 841 × 1189 | 2384 × 3370 | 4967 × 7022 | 9933 × 14043 |
| A1 | 594 × 841 | 1684 × 2384 | 3508 × 4967 | 7016 × 9933 |
| A2 | 420 × 594 | 1191 × 1684 | 2480 × 3508 | 4961 × 7016 |
| A3 | 297 × 420 | 842 × 1191 | 1754 × 2480 | 3508 × 4961 |

1 px at 72 dpi = 0.3528 mm. Going from A1 to A0 is a uniform ×1.414 scale (Figma: select the frame, press K, scale 141.4 %).

## Type sizes

Guides give sizes for A0-class posters; A1 is ×0.71. Choose from the range by viewing distance and amount of text.

| Role | A0 | A1 | A2 |
|---|---|---|---|
| Title | 85–120 pt | 60–90 pt | 42–64 pt |
| Lead / takeaway line | 40–52 pt | 28–36 pt | 20–26 pt |
| Section heading | 44–60 pt | 30–42 pt | 22–30 pt |
| Body | 28–36 pt | 22–28 pt | 16–20 pt |
| Callout / caption | 22–28 pt | 18–22 pt | 13–16 pt |
| Absolute floor | 18 pt | 14–16 pt | 11 pt |

Signage rule of thumb for checking: about 10 mm of capital height per metre of distance. A title meant to be read from 3 m needs caps around 30 mm. Cap height ≈ 0.7 × font size in points × 0.353 mm.

## QR codes

- Width ≥ scanning distance ÷ 10. A poster scanned from 0.5–1 m needs 5–10 cm. At A1 and 72 dpi, 5 cm ≈ 142 px and 6 cm ≈ 170 px.
- Quiet zone: 4 modules of light space on every side.
- Dark modules on a light background; contrast at least 4:1.
- Static codes encode the URL directly and never expire. Dynamic codes go through a redirect service, which is usually paid and stops working if the service does. Choose dynamic only when the destination must change after printing or scans must be counted.
- Error correction level Q gives margin for scuffs and glare without growing the code much.
- Always decode the generated code before printing (`scripts/qr_svg.py` does), and scan the test print with two phones.

## Print file

- Exact trim size, plus 3 mm bleed on each side when any colour or image touches the edge; extend those backgrounds into the bleed.
- Keep text and logos at least 5 mm inside the trim (safe zone); the outer margin for the layout is larger anyway (≥ 2 cm at A1).
- Raster images at 300 dpi at final size; 150–200 dpi is acceptable for parts viewed from 2 m or more. Screenshots usually arrive at 1366–1920 px wide, which is ~150 dpi at 25–32 cm printed width, so keep them at or below that size or accept softness.
- Export PDF/X-4 (or PDF/X-1a if the printer asks), fonts embedded. Convert to CMYK only if the printer requires it; check that bright UI colours still look right.
- Open the PDF at 100 % before sending: fonts, image sharpness, nothing outside the trim.
- Print an A4 or A3 proof first and read it at arm's length.

## Sources

HP large-format printing best practices https://www.hp.com/us-en/tech-takes/printing/how-to/large-format-printing-best-practices.html · Paperlust poster resolution, bleed and colour https://printshop.paperlust.co/blog?p=2248 · Instantprint poster size guide https://www.instantprint.co.uk/umbraco-media/7429/poster-size-guide.pdf · UBC font size https://wiki.ubc.ca/Science:Science_Writing_Resources/Communicating_in_the_STEM_Disciplines/Poster_Presentations/Font_size · QR sizing (Uniqode) https://www.uniqode.com/blog/qr-code-best-practices/how-to-perfectly-size-your-qr-codes · Deloitte QR minimum size https://qr.deloitte.com/help/en/article/what-is-the-minimum-size-of-a-qr-code · Colorado State, static vs dynamic QR https://www.nrel.colostate.edu/link-and-learn-how-to-use-qr-codes-to-communicate-science
