# Path of Exile 2 Research Skill

An English-first research skill for Codex and Claude Code. It covers patch history, classes, builds, mechanics, crafting, trade, progression, and the Atlas. It includes a page-indexed extract of the 1.0.0 launch notes and a Path of Building 2 export decoder.

## Install

Clone this repository as `poe2-research` inside `~/.codex/skills/` for Codex or `~/.claude/skills/` for Claude Code. If you already have a skill by that name, update its files instead. Invoke it with `$poe2-research` in Codex or `/poe2-research` in Claude Code.

## Local updates

On first use in each conversation, the skill checks Grinding Gear Games' patch notes and a relevant PoE 2 database. It records the check and verified changes in the Git-ignored `references/local-updates.md` file and reads those findings in later sessions. This needs web access and write access to the installed skill folder. [Refresh workflow](references/local-refresh.md)

## Search the notes

From inside the skill directory, run:

```sh
python -I scripts/patch_notes.py find "Opening Blow"
python -I scripts/patch_notes.py page 69
```

See the [patch digest and page index](references/patch-1.0.0.md) and the [dated launch revisions](references/patch-1.0.0-revisions.md) for context and citation guidance. GGG authored the [official patch notes](https://pathofexile2.com/community/post/683).

The [full Markdown transcript](references/patch-1.0.0-full.md) keeps the original page numbers and includes the illustrated tooltips. Search and page lookup use the repository files with Python's standard library.

## Look up passive nodes

Run `python -I scripts/tree.py node "Manifold Master"` to query GGG's passive tree. The script caches the tagged export on first use. The [bundled ascendancy reference](references/ascendancies-1.0.0.md) includes launch notables and keystones for offline reading.

Path of Exile 2 belongs to Grinding Gear Games. This is an unofficial research tool.
