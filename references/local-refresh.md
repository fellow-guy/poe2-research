# Local refresh workflow

Run this on the first use of the skill in every conversation, including when a prior session checked on the same day. Skip the startup check only if a completed check is visible in the current conversation. Continue checking live sources whenever a later question needs current prices, league status, a specific interaction, or other time-sensitive information.

## Check and save

1. Read [versions.md](versions.md) and `references/local-updates.md` if it exists. Resolve the latter from the installed skill directory, regardless of the current working directory. Read only the other references relevant to the question.
2. Look for new notes, edits, hotfixes and deployment notices on the [official PoE 2 community site](https://pathofexile2.com/community). GGG moved new PoE 2 patch notes there starting with [1.0.0](https://pathofexile2.com/community/post/683). If the site requires JavaScript or a direct post cannot be read, use web search scoped to the official domain and cross-check [GGG's Steam community announcements](https://steamcommunity.com/games/2694490/announcements/). Compare dated edits with the [versioned PoE2DB record](https://poe2db.tw/us/Version_1.0.0) or another readable copy. Verify passive nodes in GGG's tagged tree and keep patch-note edit dates distinct from realm deployment. The [legacy forum](https://www.pathofexile.com/forum/view-forum/2212) contains older notes and the [migration notice](https://www.pathofexile.com/forum/view-thread/4023062). Use the original post date, version and deployment status to distinguish a release from a thread bumped by a reply.
3. Check [PoE2DB](https://poe2db.tw/us/) or another source from [sources.md](sources.md) that covers the question. Open a versioned changelog, data snapshot or relevant record. Compare its version, date or actual values against the local notes. Use direct source links. Treat a database update as evidence about that database and its stated version. Confirm game deployment through GGG.
4. Before answering, create or update `references/local-updates.md` with the UTC check time, checked sources and their outcomes, and any verified changes. Read the latest file before writing, preserve prior findings, and add or update records by version, topic and source link so repeated checks stay deduplicated. Save concise summaries in your own words and include the old and new value when confirmed. Keep announced changes distinct from deployed changes and label data snapshots with their scope and version.
5. Use these findings to supplement the bundled references. Cite the original source in the answer. If a source is unreachable or has no verifiable update, record that outcome and retain the last verified information. A partial or failed check does not confirm that the game or database is unchanged. If the skill directory is read-only, use the verified findings for this answer and say local persistence was unavailable.

## Local file format

Use a single `Last checked (UTC)` line and the structure below. Create the file from real observations on first use.

```markdown
# Local PoE 2 updates

Last checked (UTC): YYYY-MM-DD HH:MM

## Sources checked

- Official source URL and the latest patch, announcement or access outcome.
- Database record URL and its version, verified finding or access outcome.

## Verified updates

- [Status · Version and date · Topic] Change summary. [Source](https://example.com)
```

Update the check time and source outcomes even when no new changes are verified. Leave the findings intact in that case. The Git ignore rule keeps this file local. Routine refreshes do not commit, push or fetch changes to the skill's own code.
