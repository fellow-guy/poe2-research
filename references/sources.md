# Sources for Path of Exile 2

Open entity pages and specific sections when answering; front pages are entry points. Indexes can show announced content, data without context, or several versions at once.

## Official

| Need | Entry point |
| --- | --- |
| News, launch, platforms, editions | [pathofexile2.com](https://pathofexile2.com/), [GGG on Steam](https://store.steampowered.com/news/app/2694490), [official YouTube](https://www.youtube.com/@pathofexile) |
| Patches, hotfixes, deployments | [PoE 2 community](https://pathofexile2.com/community), [1.0.0 notes](https://pathofexile2.com/community/post/683), [legacy patch forum](https://www.pathofexile.com/forum/view-forum/2212). Use the [local digest and revisions](patch-1.0.0.md) for dated citations. |
| Versioned passive node text and filter syntax names | [GGG passive tree export](https://github.com/grindinggear/poe2-skilltree-export/tree/1.0.0) (local: `scripts/tree.py`, [ascendancies-1.0.0.md](ascendancies-1.0.0.md)), [GGG 1.0 filter information](https://pathofexile2.com/community/post/1420) |
| Items for sale | [Official PoE 2 trade](https://www.pathofexile.com/trade2) (often needs a session) |
| Filters, leagues, characters, exchange, build planner format | [GGG developer docs](https://www.pathofexile.com/developer/docs) |
| Technical and account issues | [Forum index](https://www.pathofexile.com/forum), [GGG support](https://www.pathofexile.com/support) |

Make sure a thread, video or endpoint is about PoE 2, not PoE 1. For lore, use in-game dialogue, inscriptions and item text, and separate what a character claims from interpretation.

## Game data and mechanics

| Need | Entry point |
| --- | --- |
| Concepts, acquisition, version changes | [PoE 2 community wiki](https://www.poe2wiki.net/wiki/Path_of_Exile_2_Wiki), [PoE2DB](https://poe2db.tw/us/) |
| Tags, damage types, ailments | [Keywords](https://poe2db.tw/us/Keywords) |
| Skills, supports, Spirit, Meta, Lineage | [Skill Gems](https://poe2db.tw/us/Skill_Gems), [Support Gems](https://poe2db.tw/us/Support_Gems) |
| Classes, ascendancies, passives | [Ascendancy classes](https://poe2db.tw/us/Ascendancy_class), [passive tree](https://poe2db.tw/us/passive-skill-tree/) |
| Bases, uniques, currency, jewels, runes, mods | [PoE2DB](https://poe2db.tw/us/), [Modifiers](https://poe2db.tw/us/Modifiers) |
| Quests, rewards, monsters | [Quest](https://poe2db.tw/us/Quest), [passive rewards](https://poe2db.tw/us/Passive_skill), [Monster](https://poe2db.tw/us/Monster) |
| Maps, tablets, Atlas, league mechanics | [EndGame](https://poe2db.tw/us/EndGame), [Waystones](https://poe2db.tw/us/Waystones) |

Check which version each PoE2DB entity uses. The [versioned 1.0 patch record](https://poe2db.tw/us/Version_1.0.0) includes dated amendments, but a wiki entry or a surfaced game-data record alone cannot verify live behavior. If the wiki blocks fetching, say so and use PoE2DB or GGG text instead; never cite a partial result as confirming a value you could not read. ExileDB can cross-check data when it covers the version. [ExileDB methodology](https://exiledb.com/about)

## Tools and community evidence

| Tool | Use and limits |
| --- | --- |
| [Path of Building 2](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2) | Model builds and read calculation code. Check the data and app version in [Releases](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/releases); it lags big patches. Decode exports with `scripts/pob_decode.py`. |
| [In-client build guides](https://www.youtube.com/watch?v=272uflC8bPg) | GGG's guide system. Separate the format from each author's content. |
| [poe.ninja](https://poe.ninja/poe2) | Economy and character samples. Check league, date and filters. |
| [Craft of Exile (PoE 2 mode)](https://www.craftofexile.com/?game=poe2) | Crafting simulation, bound to its data and methods. |
| [FilterBlade](https://www.filterblade.xyz/?game=Poe2), [NeverSink for PoE 2](https://github.com/NeverSinkDev/NeverSink-Filter-for-PoE2) | Item filters. Validate names and syntax against the patch data. |
| [Mobalytics](https://mobalytics.gg/poe-2/builds), [Maxroll](https://maxroll.gg/poe2/build-guides) | Creator guides. Cite the individual guide and its patch; prefer reproducible PoB or tests for mechanical claims. |

For a technical claim, prefer GGG notes, game data with provenance, the author's repository or a direct test with its method. Summaries, tier lists and comments can guide the search but are not evidence.
