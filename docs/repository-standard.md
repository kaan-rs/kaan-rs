# Repository Design System & Documentation Standard

Version 1.0 · Applies to project landing pages. The profile is a directory of public work.

## First screen

Use one responsive banner, three badges and a short paragraph explaining the problem and the current state. Aim for 100–220 words in the root README. Put detailed guides, screenshots and design decisions under `docs/`. Keep source code in the layout expected by its toolchain.

| Element | Rule |
| --- | --- |
| Icon | Original pixel art on a 32 × 32 grid. Use integer coordinates, crisp edges and a 7-unit corner radius. Export a standalone 512 × 512 SVG. |
| Banner | 1200 × 268, 24 px corners, 22 px dot grid. Place a 160 px icon at (74, 54). Keep the signal on the right. |
| Title | Inter, DejaVu Sans, sans-serif. Bold, up to 86 px. Keep names short. |
| Subtitle | 25 px regular, one line under 38 characters. State what the project does. |
| Badges | Three 30 px local SVGs in order of technology, domain and maturity or purpose. Use 13 px monospace text and meaningful alt text. |
| Color | Pick one distinct primary color for the light signal, a dark ink for text and a bright companion for dark mode. Use at least 4.5 to 1 contrast for normal text. |
| Accessibility | Describe the project in real text. Include image alternatives, a light fallback and a dark source. Never rely on color alone for status. |

## Content

Use the [README template](../templates/README.md.template). Write in English, use active verbs and show commands a reader can run from a fresh clone.

1. **Features** lists up to three things that work today. Label plans explicitly.
2. **Installation** names prerequisites, access requirements and side effects before the commands.
3. **Usage** gives a minimal example and its expected result.
4. **Documentation** links to local guides, contribution instructions, security information and licensing where they exist.

Use short text-only READMEs inside subprojects. Move original language notes into clearly named files and link them from the English summary. Preserve project-specific notices. Never infer a license or expose private repositories in a public index.

## Create a project identity

Copy the [brand configuration](../assets/brand.json) and [logo structure](../assets/logo.svg) into the project's assets folder. Remove the profile flag. Set a name, subtitle, ink, primary and bright colors. Supply three short labels and twenty positive signal heights between 1 and 60. Draw an original icon with local SVG paths. The logo must use a 32 × 32 viewBox and a plain SVG root, without external references or scripts.

Run these commands from the profile checkout with Python 3.10 or newer. Replace the example directory with the target checkout.

```sh
python3 tools/brand.py ../project
python3 tools/brand.py ../project --check
```

Regeneration replaces both banners and all three numbered badges. Commit them with their sources. The checker compares generated files, parses SVG, checks section order and verifies local links in the root README and top-level documentation. Inspect both themes at desktop and phone widths, run the examples and confirm that links work on GitHub before merging. Update this document and template together when the standard changes.
