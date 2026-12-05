-- Alliance route checkpoints through 40; area suggestions, not quest completion tracking.
-- Private chat reminders only; never changes macros, bindings or action bars.
local A=FeralSetup
local route={
 {level=15,area='Darkshore - Auberdine',
  quests='Buzzbox; Washed Ashore / Beached Sea Creature; The Red Crystal; How Big a Threat?; The Cliffspring River.',
  note='Stack nearby objectives. If quests run dry, use suitable Westfall / Loch Modan / Redridge leftovers.'},
 {level=20,area="Ashenvale - Maestra's Post / Astranaar",
  quests="Bathran's Hair -> Orendil's Cure; Elune's Tear; early Raene's Cleansing; The Zoram Strand; The Ancient Statuette.",
  note="First complete The Great Cat Spirit for Cat Form. Get Astranaar's flight path; leave harder chain steps for later."},
 {level=23,area='Wetlands - Menethil Harbor',
  quests="Claws from the Deep; Young Crocolisk Skins; The Greenwarden -> Tramping Paws; early Ormer's Revenge; Digging Through the Ooze.",
  note="Stay with productive local quests first; travel here only for a worthwhile batch. Combine excavation and swamp objectives; inspect unlocked stages."},
 {level=25,area='Duskwood - Darkshire',
  quests='The Night Watch; Raven Hill; Wolves at Our Heels; Eight-Legged Menaces; The Totem of Infliction.',
  note='Establish connecting flight paths. Batch cemetery objectives; Redridge leftovers are an alternative. Skip elite finales without a ready group.'},
 {level=27,area='Wetlands return / Ashenvale if needed',
  quests="The Third Fleet / The Cursed Crew; War Banners; later Ormer's Revenge; Uncovering the Past. Ashenvale: later Raene's Cleansing; An Aggressive Defense; Culling the Threat.",
  note='Finish productive Duskwood clusters first. Avoid another boat trip while easy local quests remain.'},
 {level=29,area='Hillsbrad - Southshore',
  quests='Collect Southshore quests and group nearby coastal / foothill objectives; finish accessible Wetlands or Duskwood leftovers if more convenient.',
  note='From Wetlands, head north through Arathi toward Hillsbrad. Get the Southshore flight path. Avoid Horde towns and contested camps.'},
 {level=31,area='Arathi Highlands - Refuge Pointe',
  quests='Start suitable Refuge Pointe quests; batch nearby objectives and leave elite chains for a ready group.',
  note='Travel east from Hillsbrad and get the Refuge Pointe flight path. If available quests are too high, finish Southshore first.'},
 {level=33,area='Northern Stranglethorn - Rebel Camp / hunting camp',
  quests='Early hunting chains and Kurzen-area objectives at your level; combine nearby kills and turn-ins.',
  note='Approach from southern Duskwood. Stay on early stages; later hunting targets are harder. Desolace is an alternative if already on Kalimdor or PvP blocks progress.'},
 {level=36,area='Stranglethorn - later northern quest loops',
  quests='Continue unlocked hunting / Rebel Camp stages and suitable Booty Bay errands; skip distant or elite finales without a payoff.',
  note='Finish batches instead of running end-to-end for one quest. Arathi / Alterac leftovers or Dustwallow are alternatives if this area is exhausted or camped.'},
 {level=38,area='Riverglades - Alliance quest hubs',
  quests='Start the Alliance introduction and chain nearby hub objectives through level 40.',
  note='Use your map or current quest guide for the entrance and introductory chain. Finish productive local quests before the relocation; take appropriate STV / Arathi leftovers if locked out.'},
}
local training={
 [16]='Swipe; Rejuvenation upgrade; Aquatic quest available (combine travel with your route).',
 [18]='Maul upgrade; Faerie Fire; Hibernate; Roots / Regrowth upgrades.',
 [20]='The Great Cat Spirit; Omen of Clarity; Healing Touch / Mark upgrades; Rebirth. After learning Cat, update macros and place the Cat page out of combat.',
 [22]='Rejuvenation upgrade on a convenient trainer visit.',
 [24]='Rake; Ferocious Bite; Remove Curse; Swipe / Regrowth / Thorns upgrades.',
 [26]='Dash; Abolish Poison; Maul / Healing Touch upgrades.',
 [28]='Claw and Rip upgrades; useful healing / control upgrades.',
 [30]='Travel Form; Bash upgrade; frequently used support upgrades.',
 [32]='Ravage and useful attack / healing ranks; inspect your trainer, then /fs update for learned macros.',
 [34]='Check frequently used Bear / Cat ranks; Lacerate upgrade if talented.',
 [36]='Pounce; Frenzied Regeneration; useful healing ranks. Run /fs update for your stealth opener.',
 [38]='Check attack and healing upgrades while passing a trainer; avoid a separate long trip.',
 [40]='Dire Bear Form; check available trainer spells and your Feral capstone talent. Plan riding costs if buying a mount.',
}
local function eligible()
 local _,class=UnitClass('player')
 return class=='DRUID' and UnitFactionGroup('player')=='Alliance'
end
local function enabled()
 return not FeralSetupCharDB or FeralSetupCharDB.levelingReminders~=false
end
local function show(level,details)
 if not eligible() then
  if details then A.say('This guide is for your Alliance Druid (levels 15-40).') end
  return
 end
 level=tonumber(level)
 if not level or level<1 then return end
 if level<15 then
  if details then A.say('The agreed guide starts at level 15: Darkshore - Auberdine.') end
  return
 end
 if level>40 then
  if details then A.say('Level '..level..': this route covers 15-40; no recommendation beyond 40.') end
  return
 end
 local index=1
 for i,step in ipairs(route) do if level>=step.level then index=i end end
 local step=route[index]
 local low,high=math.max(15,level-5),math.min(40,level+5)
 local chain={}
 for i,item in ipairs(route) do
  local last=route[i+1] and route[i+1].level-1 or 40
  if item.level<=high and last>=low then
   local label=item.area..' ('..item.level..'-'..last..')'
   if i==index then label='|cff8ce0c6[YOU ARE HERE: '..label..']|r' end
   chain[#chain+1]=label
  end
 end
 A.say('Level '..level..' | Route '..low..'-'..high..': '..table.concat(chain,' -> '))
 if training[level] then A.say('Train: '..training[level]) end
 if details then
  A.say('Quests: '..step.quests)
  A.say(step.note)
  for n=level+1,40 do
   if training[n] then A.say('Next trainer stop ('..n..'): '..training[n]);break end
  end
  A.say('Candidate areas, not travel orders or quest tracking. See Leveling.html for session efficiency. Reminders: '..(enabled() and 'on' or 'off')..'. /fs guide on|off')
 end
end
function A.guide(option)
 option=(option or ''):lower()
 if option=='on' or option=='off' then
  FeralSetupCharDB=FeralSetupCharDB or {}
  FeralSetupCharDB.levelingReminders=option=='on'
  A.say('Level-up reminders '..option..' for this character.')
 elseif option=='' then show(UnitLevel('player'),true)
 else A.say('Usage: /fs guide [on|off]') end
end
local frame=CreateFrame('Frame')
frame:RegisterEvent('PLAYER_LEVEL_UP')
frame:SetScript('OnEvent',function(_,_,newLevel)
 -- UnitLevel can still report the old level during PLAYER_LEVEL_UP.
 if enabled() then show(newLevel,false) end
end)
