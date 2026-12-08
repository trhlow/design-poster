---
name: design-poster
description: Design a professional printed poster - academic/research/conference posters, capstone and thesis posters (poster đồ án, đồ án tốt nghiệp, luận văn, NCKH), project showcase or expo posters, A0/A1/A2 portrait or landscape - from brief to print-ready file, in Figma or another tool. Covers the message, a concept drawn from the project itself, layout and reading order, type sizes per paper size, colour, figures and charts, logos, QR codes, the checks before printing and the print spec (bleed, dpi, PDF/X). Use it whenever the user asks to make, redesign, critique or improve a poster or áp phích, wants a "poster cho dự án / đồ án", mentions a poster session, showcase day, A0/A1 print, #betterposter, or says a poster looks ugly, cluttered, too wordy or "like AI made it" - even if they don't say "skill".
---

# Design a poster

A poster is read standing up, from one to five metres away, by someone deciding in about three seconds whether to stop. Everything below serves three tests:

- **3 seconds:** a passer-by can say what the work is.
- **30 seconds:** without the author present, a reader gets the problem, the approach, the result and what is left.
- **3 minutes:** the author can point through it in order while talking, and the evidence (real screens, real data) holds up to questions.

If a choice does not help one of those, cut it. The evidence behind each rule, with sources, is in `references/research.md`; read it when you need to justify a choice to the user or settle a disagreement.

## Workflow

### 1. Brief before pixels

Find out, from the user or their files, before designing:

- **Purpose and reader.** Defence or showcase (council, other students: they judge how well the work is summarised), conference (peers), or promotion (customers, parents: plain language, no architecture). The reader decides vocabulary and depth.
- **Fixed requirements.** Paper size and orientation, required items and the institution's template win over everything here. Vietnamese faculties usually require: school and faculty name, school logo, title, supervisor (GVHD), students with ID (MSSV), partner organisation if any, and content covering objective, problem/current state, approach, results with main contribution and design, strengths and limitations (see `references/research.md`, "Vietnamese faculty requirements").
- **Real material.** Screenshots of the real product, real measurements (test, load, survey results), logos as files. Never invent numbers; if a figure excludes something (a slow background request, a failed run), say so in the caption or tell the user.

### 2. One message, then the words

Write a one-sentence takeaway in plain language, then the 20–30 second pitch: problem, why it matters, how the work addresses it, what the result means. Write all text before layout and keep it short: about 300–500 words for A1, up to 800 for A0 (award-winning posters average ~790 words; guides cap at 1000). Headings state the point ("Every action under 0.1 s") rather than naming the section ("Results").

### 3. A concept from the subject itself

The memorable posters build one dominant visual out of the work's own world: the room the system runs in, the device it runs on, the map, the organism, the machine. Generic layouts (cards, stat bands, icon grids) read as templated - see "Looks AI-made" below.

- Propose two or three concepts as small ASCII wireframes and let the user pick **before** building. Building full posters to discover taste is slow and frustrating for the user; a 10-line sketch is cheap.
- The hero visual takes 40–60 % of the area and sits in the upper two thirds (eye level on a portrait poster). Annotate it directly: short callouts with leader lines pointing at the part they describe, so the picture explains itself.
- Spend boldness in one place. Everything around the hero stays quiet and aligned.

### 4. Layout

- **Reading order** follows a Z (or columns, top to bottom then left to right): title and lead → problem → hero/approach → results → limits and next step → QR at the bottom right, the end of the path.
- **Grid:** one outer margin (≥ 2 cm at A1, ≥ 2.5 cm at A0), one gutter size, edges aligned. Text blocks 45–65 characters wide; never vary block widths for no reason.
- **Title band:** title (sentence case, ≤ 2 lines, no colon if avoidable), authors and supervisor, required logos small. A short lead under the title carries the takeaway.
- **White space** 25–40 % of the sheet. A crowded poster is not read, however good the content.
- Results that matter go where the eye is, not squeezed into the last strip.

### 5. Type, colour, figures

- **Type:** one family, two at most, clearly different. It must have full Vietnamese diacritics when the text is Vietnamese (Be Vietnam Pro, Inter, Arimo, Source Serif 4, Lora, EB Garamond, Noto Serif all do). Sizes per paper size are in `references/print-and-sizes.md`; the floor is the smallest text a reader at 1–1.5 m can read (≈ 16 pt on A1, 18–24 pt on A0). Sentence case everywhere; no all-caps labels except an institution name that is officially written that way.
- **Colour:** dark text on a light background. One accent taken from the subject (product UI, brand, school), neutrals, and data colours only where they encode something. Validate chart and categorical colours with a contrast and colour-blindness checker (the dataviz skill's validator if it is installed) instead of judging by eye, and never let colour be the only cue (add labels or shapes).
- **Figures beat text.** A real chart of a real result beats a big number; a real screenshot beats a description. Charts: direct value labels, no legend for a single series, no grid or box, a reference line where it makes the point, an informative title. Photos and screenshots get a thin border.
- **Logos:** transparent PNG or SVG placed straight on a light area, never boxed in white. Keep them small. International guides put logos at the bottom; Vietnamese faculties expect the school logo at the top - follow the faculty.
- **QR code:** static (encodes the URL itself, never expires) unless the link must change after printing. Width ≥ scanning distance ÷ 10 and ≥ 5 cm; a 4-module quiet zone; dark on light. Generate it with `scripts/qr_svg.py`, which also decodes it back to prove the link. Label what it opens ("Scan for the source code").

### 6. Looks AI-made: avoid these defaults

Users notice and reject them. Each is a default reached for regardless of subject:

- dark band with a single gold or neon accent; one word of the headline in a different colour;
- content chopped into identical rounded cards with the same soft shadow; icon-in-a-circle grids;
- a band of giant numbers with small labels standing in for results;
- numbered circles (01 / 02) on content that is not a sequence; ALL-CAPS eyebrow labels; strings joined with middle dots (A · B · C);
- decorative gradient blobs, mock UI chrome that carries no content.

A literal mimicry concept (the poster dressed as an app screen, a quiz, a form) can be clever but reads as "a printed web page" and confuses people who do not know the original - test it on the user before committing.

### 7. Check before calling it done

Take a screenshot of the whole poster after every structural change and look at it. Then check:

- nothing overflows the sheet or overlaps (measure content height against the frame, not just the screenshot);
- leader lines do not cross text or other objects; labels do not collide with bars or other labels;
- the 3-second and 30-second tests above, read cold;
- word count, smallest font size, contrast;
- every number traces to a real source; every logo is the real file;
- the QR decodes to the right URL.

Suggest an A3 or A4 test print before the real print: if the A4 text is readable at arm's length, the full size will be readable at a metre.

### 8. Print

Build at exact trim size, add 3 mm bleed when colour runs to the edge, keep text 5 mm+ inside the trim, images at 300 dpi at final size (150 dpi is enough for parts viewed from 2 m+), export PDF/X-4 (or what the printer asks), CMYK if the printer requires it. Details and pixel sizes per format: `references/print-and-sizes.md`.

## Building in Figma

When the poster is built with the Figma MCP tools, load the Figma skills they require first, then read `references/figma-build.md` for the patterns that worked: a fixed frame at 1 px = 1 pt, auto-layout for text blocks, absolute frames for the hero illustration, image fills reused by hash, overflow measurement, and the traps (resize locking heights, reordered children, expired upload URLs).

## Talking to the user

Report what changed and why in their language, show the poster link, and name what is still open (paper size, test print, missing material). When the user says something "looks off" without saying why, ask which of a few concrete diagnoses fits (looks like a web page / too much small detail / no focal point / concept unclear) and offer two or three directions as previews, rather than guessing a sixth redesign.
