# Attribution

Where every file in this repository comes from, and its licence.

| Folder | What | From | Licence |
|---|---|---|---|
| `fonts/` | The fonts WordKu embeds (`fonts/manifest.txt`; `fonts/simplified-chinese-manifest.txt` for the optional Simplified Chinese face) | [`storytold/craft-fonts`](https://github.com/storytold/craft-fonts) at commit `b076417b5880bd4154bd22f00695b1d28c6bea83`, plus Antonio | Each font: OFL-1.1, with its `OFL.txt`; file by file in [`fonts/ATTRIBUTION.md`](fonts/ATTRIBUTION.md) |
| `language-data/` | Spelling word lists and hyphenation patterns for proofing, with their manifest (`language-data/manifest.toml`), which says which of them a program may embed | [`storytold/craft-i18n`](https://github.com/storytold/craft-i18n) at commit `1e515422afdda2f317af430c1f9d68a5f83935b4` | Per file, in `language-data/manifest.toml`; the texts are in `language-data/licences/` |
| `locales/` | WordKu's interface translations: each locale's `warkah.tsv` (it was `wordcraft.tsv` until 26 December 2026) and the shared `common.tsv` | `storytold/craft-i18n` at the same commit (its catalogs for other apps are left out) | MIT OR Apache-2.0 (`licences/craft-i18n-LICENSE-*`); translators in [`locales/ATTRIBUTION.md`](locales/ATTRIBUTION.md) |
| `covers/` | Cover page templates: `Bisnis.docx`, `Tesis.docx`, `Teknik.docx`, `Modern.docx`, `Sederhana.docx`, and `make_covers.py`, which writes them | original work of the WordKu project (andriyanto, made with Claude), 23 December 2026: shapes and text only, no pictures, no embedded fonts | MIT OR Apache-2.0 (`LICENSE-MIT`, `LICENSE-APACHE`) |
| everything else | This repository's own text | the WordKu project | MIT OR Apache-2.0 (`LICENSE-MIT`, `LICENSE-APACHE`) |

The files from craft-fonts and craft-i18n are unchanged. Those repositories are licensed MIT OR
Apache-2.0 (`licences/`).

Some word lists in `language-data/` are under copyleft licences (GPL, LGPL, MPL) or
CC-BY-SA-3.0. They may be kept and passed on here with their licences, but WordKu does not
embed them: `language-data/manifest.toml` marks what may be embedded, and WordKu's build follows
it. Keep that manifest and its licence texts with the data.
