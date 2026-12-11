# Items, crafting and economy

## Identifying and obtaining an item

- Distinguish base, unique, variant, implicits, explicits, corruption, fractured and desecrated mods, and legacy versions. 1.0 changed many uniques: check whether a change applies to existing copies, needs a Divine Orb, or only to new drops (1.0 notes pp. 8-23). [PoE2DB catalog](https://poe2db.tw/us/)
- For a drop, identify whether it is global, boss-specific, league, quest/vendor reward or recipe. Separate "can drop" from drop rate and sample size. If there is no reliable rate, say how it is obtained and what stays unquantified.
- For caster crafting and weapon bases, read the [December 11 revisions](patch-1.0.0-revisions.md#december-11-nzt-notes-revision). Check renamed items against the [1.0 filter notice](https://pathofexile2.com/community/post/1420) and verify the new and legacy versions separately.
- For mods with the same text, confirm mod group, prefix/suffix, tier, level, range, domain and tags, and whether it comes from the normal pool or a special source (essence, desecration, rune, league). [Modifiers](https://poe2db.tw/us/Modifiers)

## Planning a crafting sequence

1. Define the target and starting state: base, item level, rarity, current affixes, blocked groups, open slots, and runes/essences/omens/fractures/corruption.
2. Read each currency's effect **in the current patch** (1.0 changed Fluxes, essences, quality cap 50%, the Forgemaster's Bench; see pp. 61-69). Note what it adds, removes, transforms or protects and what it enables next. Give stop, recovery and restart points.
3. Compute weights within the eligible pool for each step: favorable weight / total eligible weight when that rule is confirmed. When steps change the pool, branch or simulate. [Modifiers](https://poe2db.tw/us/Modifiers), [Craft of Exile (PoE 2)](https://www.craftofexile.com/?game=poe2)
4. For independent attempts with constant probability p: P(at least one success in n) = 1 - (1 - p)^n; mean attempts 1/p. Say when state, probability or cost changes between attempts. For simulations give run count, assumptions and patch.
5. Cost and restart risk with dated prices when available. Compare against buying an equivalent result or an intermediate base. In SSF use acquisition time and input rarity.

## Prices and profitability

- Give league or realm, date and time, currency and relevant filters. For gear compare base, mods and rolls, corruption, legacy status and supply. Distinguish listed price, suggested price and observed transaction. [Official PoE 2 trade](https://www.pathofexile.com/trade2)
- For currency and consumables compare unit, batch, volume, conversion and direction. If a page needs a session or returns nothing, say so and give the query or filters to use. [Currency Exchange docs](https://www.pathofexile.com/developer/docs), [poe.ninja](https://poe.ninja/poe2)
- For farming show investment per map/encounter, observed income, number of runs, time and net profit. When extrapolating, name the drops that carry the return and the variance between sessions. For SSF use the reachable target, attempts and time.
- **Launch economy**: use observed, timestamped data for the relevant league. Label estimates from scarcity and demand as predictions.
