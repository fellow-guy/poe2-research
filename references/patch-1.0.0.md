# Path of Exile 2 1.0.0 - Full Release patch notes (digest and page index)

Stacey_GGG's 1.0.0 notes, captured as a browser print on **2026-12-07 at 20:42 Lima time (UTC-5)**, four days before the planned 2026-12-11 deployment. The announcement runs PDF pages 1-81 (sign-off and author on p. 81); pages 82-90 are forum comments. [Official post](https://pathofexile2.com/community/post/683), [launch FAQ](https://store.steampowered.com/news/app/2694490/view/698783137904199598)

- Optional local PDF: see the [setup instructions](../README.md#optional-pdf-rendering). Use the official post to check images when the original capture is unavailable.
- Searchable OCR by page: [patch-1.0.0-ocr.txt](patch-1.0.0-ocr.txt). Use `python -I scripts/patch_notes.py find "<regex>"` to get the page of a hit.

## Reliability of the OCR

- Body text (bullet lists) is reliable. **Image tooltips are not**: ascendancy trees (pp. 3-7), skill cards and unique item cards produce garbled lines. Render the page (`scripts/patch_notes.py render N`) and read the image before quoting numbers from them.
- Pages 1-2 of the print are cropped on the left by the site's navigation overlay, so first words of some lines are missing.
- Check ranges, signs, negations and qualifiers (increased / more / less / additional / previously) before reproducing a line. Notes describe the change at publication; later hotfixes and notes edits override them.

## Page index

| PDF pages | Content |
| --- | --- |
| 1-3 | Acts 5-6, interlude removal, Conquerors of Wraeclast league, league rewards, macOS and Turkish |
| 3-5 | Duelist: Knight ascendancy tree (image), Master at Arms (listed, no tree image), sword bases and new skills |
| 5-8 | Shadow: Assassin and Infiltrator trees (images), dagger and trap bases, new skills |
| 8-23 | New uniques, reworks and rebalances; whether existing items change or need a Divine Orb |
| 23-27 | General player changes: Opening Blow, ailments, crit, flasks and charms, dual wield, Spirit effects |
| 27-34 | Ascendancy balance by class |
| 34-36 | Passive tree: refund, jewel sockets, keystones, charges, removed sources |
| 36-48 | Gem Reshaping, general skill rules, per-weapon and per-skill changes, item-granted skills |
| 48-61 | New and changed supports, including Lineage supports, tiers and compatibility |
| 61-69 | Crafting, bases, currency, runes, modifiers, jewels, flasks, quality |
| 69-71 | Atlas tree, Waystones, league pinnacle bosses, tablets, league encounters, monsters |
| 71-73 | Quests and migration, UI, controller, co-op, Death Recap, MTX, general improvements |
| 73-81 | Bug fixes: gameplay, progression, UI, audio |

## Changes behind frequent questions

### Campaign, classes and league (pp. 1-8, 71)

- Acts 5 and 6 complete the campaign: 24 areas, 18 new unique bosses, 20+ new Champion Rare encounters. Interludes are removed and their content moved elsewhere. Early Access characters in an interlude return to Kingsmarch (Act 4); characters with endgame access keep it. Character creation in the Early Access leagues closed with 1.0. (pp. 1-2, 71)
- **Duelist** (swords): ascendancies **Knight** and **Master at Arms**. The notes show the Knight tree (Honourbound / Valour, Lead the Crusade, Glorious Entrance - Liberator's Chariot, Esteemed Mentor - Summon Squire, Righteous Bastion, Bannerlord with five standards: Maraketh, Karui, Vaal, Ezomyte, Kalguuran). Master at Arms is listed as a new ascendancy with no tree image, so its nodes are **not documented in these notes**. Over 20 one-hand and 20 two-hand sword bases. (pp. 3-5)
- **Shadow** (daggers, traps, shades; patron Prospero): ascendancies **Assassin** (Soul Collector / Killstreak, Reaper's Touch, Lethal Venom / Necrotic Poison, Prospero's Blade coins, Veil of Night and Elusive Shade with Into the Shadows, First Blood - Bloodstalker, Marked for Death - Assassin's Mark, Dark Fortune - Darkness and Shadowcloak; pp. 5-6) and **Infiltrator** (Stolen Sight, Leave No Trace detonators, Expert Planning, Perfect Crime - Scapegoat, and heist "Target" nodes: Maligaro's Workshop - Neurotoxin and Spectral Impale, Cadigan's Forge - Runeforging / Runic Ward, The Lord's Labyrinth; pp. 6-7). Over 20 dagger and 20 trap bases. Node names were checked on the rendered pages; read the values there too.
- New Duelist-themed skills (p. 4-5) include Cyclone, Arcane Parry, Blade Conduit, Charged Slash, Earthrend, Echoing Strikes, Engage, Eviscerate, Perforate, Rain of Steel, Rending Dash, Skewer, Worldcutter. Shadow skills (p. 7-8) include Blade of Night, Blade Vortex, Cobra Lash, Ethereal Knives, Detonate, Eclipse, Nightmare and a set of traps (Cluster, Concussive, Electrocution, Fire, Freezing, Null, Poison).
- **Conquerors of Wraeclast** league: Varric, recruitment and 70+ campaign points of interest; three endgame factions, sieges, fortresses; commanders take troops and Waystones to clear maps; treasuries can give a material that reforges gear replacing unwanted modifiers with random fractured ones. Challenge rewards: pieces of the **Lordsworn Armour Set** at 2, 4, 6 and 8 challenges. (pp. 1-2)

### Mechanics and builds (pp. 23-38, 48-61)

- **Opening Blow**: a hit is an Opening Blow if the enemy is at or above a life threshold before the hit: 65% normal, 80% magic, 90% rare, 95% unique. (pp. 23-24)
- **Poison** base duration 4 s (was 2). **Necrotic Poison** is a separate kind outside the normal poison limit. **Bleeding** base magnitude is 30% of pre-mitigation physical hit damage per second (was 15%). **Ignite** 5 s (was 4). **Exposure** -30% elemental resistance by default (was -20%). **Withered** gives 5% increased damage over time taken per stack, up to 10. **Corrupted Blood** reworked: a debuff (capped at half max life) that doubles life lost from damage while it lasts; excess life recovery removes it harmlessly. (pp. 23-24)
- **Critical Weakness**: +1% total crit chance per stack, 8 s (was 4), max 10 stacks (was 20). Almost all increased crit chance sources removed from the passive tree. (pp. 24, 35)
- **Impale** easier to apply, default limit 20 stacks (was 60); extracting it from a poisoned target causes an explosion. **Armour Break** 15 s (was 12); Fully Broken Armour 25% increased physical damage taken (was 20%). (p. 24)
- **Freeze and Pin** can be consumed multiple times: normal/magic once, rare twice, unique three times. (p. 24)
- Charm slots can go up to **6** (was 3); flask passives roughly doubled to 2.5x. (pp. 24, 35)
- Passive tree refund for existing characters; jewel sockets moved off attribute highways (**63 jewel sockets**), `/reclaimjewels` recovers missing jewels. Charge-maximum sources removed except notables that now give +1. (pp. 34-35)
- **The Hooded One** reshapes skill and support gems into uncut gems of the same type and level for gold. (p. 36)
- Total Attack Time replaced by **Added Attack Time** (global attack speed now fully applies; some travel skills get a minimum). Most cooldowns now start when the effect begins, so being interrupted no longer triggers the cooldown. (pp. 36-37)

### Items, Atlas and client (pp. 8-24, 61-73)

- Uniques: each entry says whether existing copies change, need a Divine Orb, or only new drops have the change. (pp. 8-23)
- Item quality hard cap **50%** (was 40%). Reforging Bench renamed **Forgemaster's Bench**. Chilling/Blazing/Crackling/Void Fluxes transform a single random modifier. (pp. 62, 69, 73)
- **Core Atlas tree** redesigned: **75 points** to complete, from icon maps in fortresses or quest objectives; most players should finish it around the fortress pinnacle boss. League pinnacle bosses give **3 points** (was 6) to their tree, except Expedition. Fragment drop scaling, map failure on death and Omen drops also changed - read pp. 69-70. (p. 69)
- Client: Death Recap, inspecting panels while paused, switching between mouse/keyboard and controller mid-game, two-account local co-op, English item names option, macOS, Turkish, FSR 4.1 / DLSS 4.5 / XeSS 3.0, log into town with Shift. (pp. 3, 71-73)
