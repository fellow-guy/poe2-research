# Path of Exile 2 Research Skill

An English-first research skill for Codex and Claude Code. It covers patch history, classes, builds, mechanics, crafting, trade, progression, and the Atlas. It includes a page-indexed extract of the 1.0.0 launch notes and a Path of Building 2 export decoder.

## Install

Clone this repository as `poe2-research` inside `~/.codex/skills/` for Codex or `~/.claude/skills/` for Claude Code. If you already have a skill by that name, update its files instead. Invoke it with `$poe2-research` in Codex or `/poe2-research` in Claude Code.

## Search the notes

From inside the skill directory, run:

```sh
python -I scripts/patch_notes.py find "Opening Blow"
python -I scripts/patch_notes.py page 69
```

See the [patch digest and page index](references/patch-1.0.0.md) for context and citation guidance. GGG authored the [official patch notes](https://pathofexile2.com/community/post/683).

## Optional PDF rendering

Save a PDF of the official post as `sources/poe2-1.0.0-patch-notes.pdf`, install PyMuPDF with `python -m pip install pymupdf`, and run `python -I scripts/patch_notes.py render 5`. The page index follows the original browser capture, so a new print may paginate differently. The repository excludes the PDF.

Path of Exile 2 belongs to Grinding Gear Games. This is an unofficial research tool.
