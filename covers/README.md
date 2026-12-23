# Cover page templates

Cover pages for WordKu's Insert › Cover Page, A4, one page each. The feature that lists and
inserts them is not written yet.

| File | Style |
|---|---|
| `Bisnis.docx` | navy side band, orange accents, Antonio title |
| `Tesis.docx` | double frame, centred Source Serif 4 |
| `Teknik.docx` | dark title block with ruled field, document data rows |
| `Modern.docx` | circles in teal and sand, Source Sans 3 |
| `Sederhana.docx` | white page, one red square, a rule |

They are written by `make_covers.py` (`python3 covers/make_covers.py`): rectangles, ellipses and
text boxes only, no pictures, placed from the page's top left with no margins. The text in
square brackets is for the user to replace. Fonts: Antonio, Source Sans 3 and Source Serif 4
(all OFL-1.1, shipped with WordKu); no font is embedded in the files. Change a cover by changing
the script and running it again.

Every template here must be the WordKu project's own work or licensed for redistribution (an
SPDX licence in WordKu's allowlist), and so must every picture and font inside it. Templates
downloaded from template sites, or taken from Microsoft Office, are not allowed. Each file gets a
row in `../ATTRIBUTION.md`.
