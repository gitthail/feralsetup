FERAL SETUP 3.10.0 — FIXED QE VERSION

FROST MAGE QE
Restart WoW, log into your Mage and run /fs setup out of combat on page 1.
Repeat after training or changing talents. /fs undo restores your original bars
and keys. Setup replaces eight same-name FS macros and sets explicit targeting.
Unlearned native spells leave empty slots. Macros can appear before training.

Q / E         Frostbolt / Ice Lance. Each uses Fireball until learned.
Shift+Q / E   Fire Blast / Cone of Cold (hold Shift for both)
R / Shift+R   Blizzard / Arcane Explosion
1 or T        Frost Nova
2 / X         Counterspell / Polymorph, hostile mouseover then target
Shift+2 / X   Hold Shift for focus only on either key
B / J         Blink / Ice Barrier
Alt+1 / Alt+2 Ice Block / Cold Snap
3 or Alt+X    PvP trinket in top slot (13)
Alt+R         Evocation
C / 8         Remove Lesser Curse / Arcane Intellect, friendly hover, target,
              then self. Alt forces self.
9             Ice Armor or Frost Armor
Shift+Space   Set focus. Alt+Shift+Space clears it.
Alt+Z / Alt+B Healing potion / Healthstone
P / [ / ]     Bandage / food / drink
L / backslash Mana potion / mount. Check preserved items with /fs items.
Shift+D       Toggle damage meter. Cmd mirrors Alt on Mac.

REVIEW AFTER PLAYING
- Frost assumed. Try swapping E and Shift+Q if Fire Blast gets more use.
- B puts Blink on the Prowl key. Try 1 for Blink if T alone covers Nova.
- R favors ranged pulls. Swap with Shift+R if you mostly fight close up.
- Blink and Ice Block interrupt your cast even when unavailable. Counterspell
  interrupts with a valid hostile unit. Review this and mouseover priority in PvP.
- Keep 3 for the trinket and Alt+R for mana, or revisit for PvE.
- Review armor preference, mana gems, Slow Fall and conjuring later.

DRUID QE
This package contains only the QE key map. No in-game layout switch.
Cat Q = Claw, E = Rake; Shift+Q = Bite, Shift+E = Rip.
Bear Q = Maul, E = Swipe; Shift+Q = Primal Bite, Shift+E = Lacerate.
1/2 keep the form controls; 3 = PvP trinket (equipped slot 13), 4 = Faerie Fire.
Shift+4 targets focus. T/X stay Roots/Hibernate; Alt/Cmd+X still uses the trinket.
Replacing the addon files does not change saved bars or bindings by itself.
Install only one FeralSetup folder at a time.

RESOURCE KEY REPAIR IN 3.9.2
After replacing the files, /reload, then /fs form in your current form.
This now applies and verifies the package bindings, including Alt/Cmd+R for
resource button 9, before filling the page. Binding failure leaves the page
and saved snapshot unchanged. Existing macro bodies are reused.

INSTALL OR UPGRADE (including from 3.9.0)
Replace the FeralSetup folder and restart WoW. Out of combat:
1. Human form, main action page 1: /fs setup
2. Enter Cat: /fs form
3. Enter Bear: /fs form
4. Check all three pages, then: /fs save

Human attacks are Moonfire/Wrath/Starfire/Hurricane. The resource macro is
visible on main-bar button 9 and Shift+W Faerie Fire on right-bar button 12.
Rebuild all three pages once; /fs targeting or /fs bindings alone cannot place
these changes. Personal item slots are preserved and their actual contents reported.
Unlearned native spell slots are empty. See KEYBINDS.txt for this version.

Windows: use Alt. Mac: use Alt or Command. The same package supports both;
Command bindings are installed only on Mac, with native modifier names/order.
Old conflicting Command assignments, including Cmd+C = potion, are cleaned up.

Shift+W and Z = normal hover/target Faerie Fire; Shift+Z = focus.
Alt/Cmd+D Barkskin; +S Bear regeneration; +E Nature's Grasp; +R resources
(Cat Shifting Power / Bear Enrage / human self-Innervate).

TARGETING
Heals/cures/buffs: Cmd/Alt self; otherwise friendly living mouseover ->
friendly living target. Heals F/G/5 fall back to self ONLY in human form;
no friendly recipient while shapeshifted means no heal cast. Deliberate ally
healing can still leave form. Cures/buffs keep their existing self fallback.
Shift alone does nothing on friendly macros.
CC/charge/FF: Shift hostile focus (except Shift+W, always normal targeting); otherwise hostile living mouseover ->
hostile living target. Invalid focus does not fall back.
Moonfire: hostile hover -> hostile target. Rebirth: dead ally hover -> target.
Native mouseover off; native modified self/focus NONE. Ctrl remains free.
Only H / Leave Form explicitly cancels form. Casting relies on the client's
autoUnshift=1, set out of combat. No mana/range/LOS-aware secure cancellation
is claimed. A valid target outside range stays the chosen target, not fallback.

STEALTH FALLBACKS
R: Shred until Ravage learned, then stealthed Ravage / normal Shred.
1: Dash until Pounce learned, then stealthed Pounce / normal Dash.
Dash must itself be learned. Alt+Q always selects Cat Dash.
/fs update refreshes learned-opener choices after training.
Native attack spell ranks still need manual replacement after training.

COMMANDS (both /fs and /feralsetup accepted)
/fs setup              Install this version's human page, fixed bars and bindings.
/fs form               Apply/verify package bindings and place current form page; reuse macros.
/fs targeting          Refresh macros, targeting settings and fixed bindings.
/fs bindings           Reapply this version's bindings; leave bars unchanged.
/fs update | install   Replace same-name macros, detect learned forms/openers.
/fs save               Snapshot and reload to persist data.
/fs restore            Restore saved actions/bindings/settings/macros; then /reload.
/fs undo               Restore pre-setup snapshot; then /reload.
/fs status             Package edition, pages, targeting settings and spell checks.
/fs items              Actual contents of preserved consumable/mount slots (read-only).
/fs guide [on|off]     Route within +/-5 levels, [YOU ARE HERE] marker; Alliance 15-40.

Resource and Shift+W macros recover through their visible bar slots. Legacy
direct macro bindings on managed keys are also captured when making backups.
Item reports identify empty/wrong-type actions; inspect item names and custom
macros yourself to confirm the intended potion, food or mount. Nothing auto-fills.

The old /fs a, /fs b and setup/bindings layout arguments are disabled.
An old saved A/B preference cannot change this package's installation.
No automatic layout restoration, spell execution or combat decision scripts.
34 templates, new entries in General Macros. Same-name definitions replaced;
unrelated macros preserved. Nothing auto-installs just from copying files.
Rogue remains a guide proposal.
See OFFLINE_TESTS.txt for checks and live-client limits.
