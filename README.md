# Hunter2

A novelty TrueType font that turns everything you type into asterisks, except for when you type [hunter2](https://knowyourmeme.com/memes/). This thing is mostly AI-generated and probably not for production use!

![Hunter2 font example showing asterisks and revealed hunter2](example.png)

There are two fonts, the regular one and an experimental version that reveals the last character typed until you type the next character. Kind of flawed and it never hides the last character. However, the concept can be made workable with a small amount of css. 

| Input | Hunter2 | Hunter2Peek |
| --- | --- | --- |
| `hunter` | `******` | `*****r` |
| `hunter2` | `hunter2` | `hunter2` |
| `Hunter2` | `*******` | `******2` |

**Use sample text only.** The underlying text remains readable and copyable. Applications may use fallback fonts for unsupported characters.

## Quick start

On Windows (PowerShell), run [build.ps1](build.ps1) to set up `.venv`, install dependencies if missing, compile both fonts, update `demo/index.html`, and run the verification suite:

```powershell
.\build.ps1
```

Optional flags: `-Install` forces dependency reinstall/upgrade from `requirements.txt`, and `-NoTest` skips `test.py`.

Or run the steps manually (Python 3.12+; tested on Python 3.14 x64, with `fonttools` and `uharfbuzz`):

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe build.py
.\.venv\Scripts\python.exe test.py
```

The build regenerates `fonts/Hunter2.ttf`, `fonts/Hunter2Peek.ttf`, and the standalone `demo/index.html` without downloading fonts.

## Source map

- [build.ps1](build.ps1) creates/reuses `.venv`, installs dependencies when needed, builds both fonts, and runs `test.py`.
- [build.py](build.py) draws the asterisks, imports DM Mono outlines, compiles the TTX + OpenType feature files, and embeds both fonts in `demo/index.html`.
- [test.py](test.py) verifies demo embedding, font metadata, glyph outlines, and HarfBuzz OpenType shaping via `uharfbuzz`.
- [Hunter2.ttx](src/Hunter2.ttx) and [Hunter2.fea](src/Hunter2.fea) define metrics, metadata, and the lowercase match (plus optional `ss01` Word diagnostics).
- [Hunter2Peek.ttx](src/Hunter2Peek.ttx) and [Hunter2Peek.fea](src/Hunter2Peek.fea) add the final-character preview.
- [DMMono_400Regular.ttf](src/DMMono_400Regular.ttf) supplies the source letterform outlines.
- [demo.html](src/demo.html) contains the CSS timer and input pattern template.

## Try it after building

Open [the offline demo](demo/index.html) in a browser. Both fonts are embedded. Each one-character edit changes the parity of the input length. CSS switches between two animations that temporarily select `Hunter2Peek`, then return to `Hunter2`. There is no JavaScript. Even-length pastes may skip the animation. Backspace can reveal the previous character.

## Install

On Windows, open [Hunter2.ttf](fonts/Hunter2.ttf) and choose Install. Replace older versions with the same family name. Restart Word and select Hunter2. In the Font dialog (Ctrl+D), open Advanced, choose Standard and Contextual ligatures, and enable contextual alternates. Apply those settings to the paragraph style to keep them on new lines. Try typing `xhunter2x` in a single formatting run.

[Hunter2Peek.ttf](fonts/Hunter2Peek.ttf) is optional. It shows the last printable ASCII character of a shaping run. Only the HTML demo supplies a timer. A change in formatting or script may split a match.

## Troubleshooting

- **`hunter2` still shows as asterisks in Word:** Enable both Standard and Contextual ligatures and Contextual alternates in the Font dialog (`Ctrl+D` → Advanced), and make sure all seven characters share a single formatting run.
- **Old version still appears after rebuilding on Windows:** Uninstall the previous font entry or restart the application after replacing the installed `.ttf` file.
- **Some characters are not masked:** Only printable ASCII is mapped to asterisks; other scripts, emoji, or symbols fall back to another font in the host application.

## Credits

The glyphs are adapted from [DM Mono](https://github.com/googlefonts/dm-mono), copyright 2020 The DM Mono Project Authors. The fonts and their TTX sources are distributed under the [SIL Open Font License 1.1](OFL.txt).
