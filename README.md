# Hunter2

A novelty TrueType font that turns printable ASCII into asterisks except for the exact lowercase sequence `hunter2`.

| Input | Hunter2 | Peek |
| --- | --- | --- |
| `hunter` | `******` | `*****r` |
| `hunter2` | `hunter2` | `hunter2` |
| `Hunter2` | `*******` | `******2` |

**Use sample text only.** The underlying text remains readable and copyable. Applications may use fallback fonts for unsupported characters.

## Source map

- [build.py](build.py) draws the asterisks, imports DM Mono outlines and builds both fonts.
- [Hunter2.fea](src/Hunter2.fea) defines the lowercase match. The optional ss01 feature contains the original Word diagnostics.
- [HunterTwoPeekSmooth.fea](src/HunterTwoPeekSmooth.fea) adds the final-character preview.
- The TTX files hold glyph order, character mapping, metrics and metadata.
- [demo.html](src/demo.html) contains the CSS timer and input pattern.

## Try it after building

Open [the offline demo](demo/index.html) in a browser. Both fonts are embedded. Each one-character edit changes the parity of the input length. CSS switches between two animations that temporarily select Peek, then return to Hunter2. There is no JavaScript. Even-length pastes may skip the animation. Backspace can reveal the previous character.

## Install

On Windows, open [Hunter2.ttf](fonts/Hunter2.ttf) and choose Install. Replace older versions with the same family name. Restart Word and select Hunter2. In the Font dialog (Ctrl+D), open Advanced, choose Standard and Contextual ligatures, and enable contextual alternates. Apply those settings to the paragraph style to keep them on new lines. Try typing `xhunter2x` in a single formatting run.

[HunterTwoPeekSmooth.ttf](fonts/HunterTwoPeekSmooth.ttf) is optional. It shows the last printable ASCII character of a shaping run. Only the HTML demo supplies a timer. A change in formatting or script may split a match.

## Build and test

Use Python 3.12 with a Pillow wheel that includes RAQM. From the repository root in PowerShell run

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe build.py
.\.venv\Scripts\python.exe test.py
```

The build regenerates both fonts and the standalone demo without downloading fonts.

## Credits

The glyphs are adapted from [DM Mono](https://github.com/googlefonts/dm-mono), copyright 2020 The DM Mono Project Authors. The fonts and their TTX sources are distributed under the [SIL Open Font License 1.1](OFL.txt).
