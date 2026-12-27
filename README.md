# FeralSetup — Q/E

Personal WoW Forever Druid and Frost Mage controls, recovery snapshots and leveling advice. **Q/E is the only supported layout.** The former Numbers layout and separate variant packages have been removed.

**[Download FeralSetup.zip](https://github.com/gitthail/feralsetup/raw/refs/heads/main/FeralSetup.zip)** · [Controls guide](docs/Guide.html) · [Leveling guide](docs/Leveling.html) · [Full key map](FeralSetup/KEYBINDS.txt)

The ZIP extracts to one **FeralSetup** folder, ready for `Interface/AddOns`. It includes both offline HTML guides and supports Windows and Mac. The canonical source is `FeralSetup/`; there are no variant folders or in-game layout switches.

## Frost Mage Q/E · v3.10.0

Restart WoW and run `/fs setup` on your Mage out of combat on page 1. Repeat after training. Q/E use Frostbolt and Ice Lance with Fireball as the early fallback. Shift+Q/E use Fire Blast and Cone of Cold. See the [full map and decisions to review](FeralSetup/KEYBINDS.txt). The leveling route and form commands are Druid-only.

## Druid Q/E controls

| Key | Cat | Bear | Human |
| --- | --- | --- | --- |
| Q | Claw | Maul | Moonfire |
| E | Rake | Swipe | Wrath |
| Shift+Q | Ferocious Bite | Primal Bite | Starfire |
| Shift+E | Rip | Lacerate | Hurricane |
| 1 | Dash / stealthed Pounce | Bash | Roots |
| 2 | Cat Charge | Bear Charge | Hibernate |
| 3 | PvP trinket | PvP trinket | PvP trinket |
| 4 | Faerie Fire | Faerie Fire | Faerie Fire |

Shift+1/2 focus eligible controls. Shift+W, Z or 4 uses Faerie Fire; Shift+Z or Shift+4 targets focus. T/X remain Roots/Hibernate. The trinket macro uses equipped slot 13; Alt/Cmd+X is its alternate shortcut.

- **Alt/Cmd+R:** Cat Shifting Power / Bear Enrage / human self-Innervate, visible on main bar button 9.
- **Alt/Cmd+D:** Barkskin; **+S:** Bear Frenzied Regeneration; **+E:** Nature's Grasp.
- **F/G/5 heals:** living friendly hover or selected target; self fallback only in human. Alt/Cmd deliberately forces self. Cures/buffs retain their previous self fallback.

Only H forcibly cancels form. Client-side failed-cast form retention is not guaranteed. R uses Shred until Ravage is learned; Cat control 1 uses Dash until Pounce is learned. Run `/fs update` after training to refresh these choices.

## Install or upgrade

Replace the old addon folder with the ZIP's `FeralSetup` folder and restart WoW. Out of combat:

1. Human form, main action page 1: `/fs setup`.
2. Enter Cat: `/fs form`.
3. Enter Bear: `/fs form`.
4. Check all pages, then `/fs save`.

**When migrating from Numbers, rebuild all three pages.** Copying files alone does not update saved bars or bindings. If already using the current Q/E layout, this consolidation does not change your key map; `/reload` loads the updated guide.

Personal item slots are preserved. Unlearned native spell slots are empty; native spell-rank upgrades remain manual. Windows installs Alt bindings; Mac installs those plus Command equivalents. Snapshots and preferences live separately in WoW's WTF folder. Old `/fs a` and `/fs b` commands explain that switching is unavailable and make no changes.

## Level 31 and the route through 40

The offline guide defaults to **31**, highlighting **Arathi Highlands — Refuge Pointe**. Its level selector updates the full route within five levels below and above the chosen level. `/fs guide` uses your real in-game level automatically and marks the recommended stage with `[YOU ARE HERE]`.

- `/fs guide on|off` toggles level-up reminders; manual lookup still works.
- `/fs bindings` reapplies Q/E bindings without changing bars.
- `/fs items` reports preserved item slots, including empty slots and unverified custom macros.
- `/fs restore` restores the saved snapshot; `/fs undo` restores the pre-setup snapshot. Follow with `/reload`.
- `/fs status` displays the package edition and targeting settings.

## Build and validation

```sh
python3 -m pip install lupa
python3 tests/test_bindings.py
python3 tests/test_setup.py FeralSetup mac
python3 tests/test_setup.py FeralSetup windows
python3 tests/test_leveling.py
python3 scripts/build_release.py
node tests/test_guide.cjs
node tests/test_leveling_guide.cjs
```

The build generates `docs/Guide.html`, updates the offline route data from `FeralSetup/Leveling.lua`, and creates the single root `FeralSetup.zip`. It also refreshes both HTML guides in the source addon folder. The controls guide can generate the same offline ZIP. Optional output arguments are for build tooling, not alternate layouts.

Tests simulate WoW APIs, bindings, macro conditions, recovery, route boundaries and offline downloads. Live key delivery and casting are not verified. See [validation notes](FeralSetup/OFFLINE_TESTS.txt).
