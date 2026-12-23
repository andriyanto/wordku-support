# wordku-support

Data that [WordKu](https://github.com/andriyanto/wordku) is built with but does not keep in its
own repository: fonts, proofing data, interface translations and, later, cover page templates.

| Folder | What | How WordKu uses it |
|---|---|---|
| `fonts/` | Fonts embedded in the program (`fonts/manifest.txt`) | `CRAFT_FONTS_DIR` = this repository's root |
| `language-data/` | Spelling word lists and hyphenation patterns | `CRAFT_I18N_DIR` = this repository's root |
| `locales/` | Interface translations (`<locale>/wordcraft.tsv`, `common.tsv`) | `CRAFT_I18N_DIR` = this repository's root |
| `covers/` | Cover page templates (A4) | to be installed with WordKu (the feature is not written yet) |

WordKu pins one commit of this repository (`wordku-support.rev` in WordKu) and its builds check
it out. A change here reaches WordKu only when that pin is moved, in a WordKu pull request.

## Rules

- Every file is licensed for redistribution, and recorded in [`ATTRIBUTION.md`](ATTRIBUTION.md)
  (fonts in [`fonts/ATTRIBUTION.md`](fonts/ATTRIBUTION.md)) in the same change.
- A font added to `fonts/manifest.txt` is embedded in WordKu: give its SHA-256 and its licence
  file there.
- No fonts, templates or pictures from Microsoft Office or other commercial products, and none
  "free for personal use" only.
- `main` changes through a pull request.

## Where it came from

The fonts, proofing data and translations were copied on 23 December 2026 from
[`storytold/craft-fonts`](https://github.com/storytold/craft-fonts) and
[`storytold/craft-i18n`](https://github.com/storytold/craft-i18n), at the commits WordKu was then
built with (see `ATTRIBUTION.md`), so WordKu no longer depends on those repositories.

Licence of this repository's own text: MIT OR Apache-2.0. Every other file keeps its own licence.
