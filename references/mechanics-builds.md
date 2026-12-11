# Mechanics, gems and builds

## Interactions and calculations

1. **Identify the source of the effect.** Gem level and quality, variant, text, tags, conditions and the version it last changed. Start from the entity and its [Keywords](https://poe2db.tw/us/Keywords). For a 1.0 change, check the [launch revisions](patch-1.0.0-revisions.md) and use `scripts/patch_notes.py find "<name>"` to locate the original note.
2. **Who produces it and who receives it.** Player, ally, minion, totem, trap, target, or a specific part of the skill. Distinguish hit, damage over time, ailment, build-up (stun, freeze, electrocute, pin) and detonation. For conversion, added damage and scaling, confirm order, eligibility and tag inheritance in PoE 2.
3. **Damage.** Base, local and global modifiers, increased vs more, crit (1.0: crit chance mostly from gear/skills, Critical Weakness adds to total chance), damage taken and mitigation. Apply each term only when its condition holds. For projectiles, overlapping areas and repeats, check how many times one enemy can be hit.
4. **Defense.** Split avoidance (evasion, deflection, block, dodge roll), mitigation (armour, resistances, damage taken from ES/Spirit effects), max hit and recovery (life/mana flasks, regen, leech, ES recharge, charms). Name the damage type, hit size and frequency, boss vs map, and conditional effects.
5. **Show inputs, units and a numeric example** when it helps. If an interaction is unresolved, propose a test with one isolated variable, enough repetitions and an observable result. Label inference.

Support compatibility: read the support's text restrictions, which part of the skill you want to modify (1.0 clarified that e.g. throwing a trap is not a hit), the support's tier and whether it is enabled. A shared tag helps find candidates but is not proof. Remember a support can usually be used only once across all skills. [Skill Gems](https://poe2db.tw/us/Skill_Gems), [Support Gems](https://poe2db.tw/us/Support_Gems)

## Reviewing with Path of Building 2

- Collect the code or link, class, main skill, goal, budget and league. Decode with `python -I scripts/pob_decode.py <link> --json` and read `targetVersion`, tree specs, skill groups, item sets and config. [Path of Building 2](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2), [GGG planner format](https://www.pathofexile.com/developer/docs)
- **Node text**: verify every ascendancy notable or keystone a build uses with `python -I scripts/tree.py node "<name>"` (official launch export) before trusting a guide's description.
- **1.0 support in PoB** starts with [v0.25.0](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/releases/tag/v0.25.0) for the tree and third weapon set. Check feature coverage separately.
- **Pre-1.0 exports**: the 1.0 tree refund, crit removal, ailment changes and Added Attack Time make old numbers unreliable. Flag every node, support and unique the build relies on that appears in the 1.0 notes.
- Check config assumptions: enemy type and resistances, distance, charges and buffs, curse coverage, ailments, number of hits, uptime, active weapon set, mana/Spirit/cooldown limits. Compare like with like and show sustained vs peak when they differ.
- Order upgrades by goal and cost. For leveling give skill swaps and requirements. For a league starter identify the must-have enablers and SSF vs trade alternatives. For endgame check survival and damage against the specific encounter.
- For popularity compare the same mode, league, level bracket and date on [poe.ninja](https://poe.ninja/poe2). Ladders are samples of player choice, not performance proof.

If PoB and the game disagree, link the PoB version or calculation code, check whether the feature is implemented, and report model and observation separately. [PoB 2 releases](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/releases)

## Comparing classes or ascendancies (e.g. "how will Duelist/Assassin compare?")

Before launch this is a **prediction**: say so. Compare on concrete axes - league-start gear dependence, clear, single target, defenses, Spirit/support needs, unknowns (nodes not shown in the notes, untested numbers) - and cite current skill text and passives from the [tagged 1.0 tree](https://github.com/grindinggear/poe2-skilltree-export/tree/1.0.0) or dated skill records. After launch, add poe.ninja samples and creator tests with dates.
