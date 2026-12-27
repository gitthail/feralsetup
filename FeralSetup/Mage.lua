-- Select data only. The installer still requires an explicit command.
local _,class=UnitClass('player')
if class~='MAGE' then return end
local druid=FeralSetupLayout
local main,support,selfbar,utility={},{},{},{}
local bindings,macros={},{}
for _,bar in ipairs({main,support,selfbar,utility}) do
 for i=1,12 do bar[i]={kind='skip'} end
end
local function spell(name,fallback)
 return {kind='spell',name=name,fallback=fallback}
end
local function macro(name,body)
 name='FS '..name
 macros[#macros+1]={name=name,body=body}
 return {kind='macro',name=name}
end
local function friendly(name,spellName)
 return macro(name,'#showtooltip\n/cast [mod:alt/cmd,@player][@mouseover,help,nodead][help,nodead][@player] '..spellName)
end
local hostile='[mod:shift,@focus,harm,nodead][nomod:shift,@mouseover,harm,nodead][nomod:shift,harm,nodead]'
-- Share physical slots and key names, but never edit Druid macros.
for _,key in ipairs({'W','A','S','D','SPACE','TAB','Q','E','SHIFT-Q','SHIFT-E','R',
 '1','2','SHIFT-2','3','ALT-X','META-X','B','J','ALT-R','META-R','X','SHIFT-X',
 'C','8','9','SHIFT-SPACE','ALT-SHIFT-SPACE','SHIFT-META-SPACE','SHIFT-D',
 'ALT-Z','META-Z','ALT-B','META-B','P','[',']','\\','L'}) do
 bindings[key]=assert(druid.bindings[key])
end
for _,mod in ipairs({'ALT-','META-'}) do
 bindings[mod..'1']='MULTIACTIONBAR2BUTTON1'
 bindings[mod..'2']='MULTIACTIONBAR2BUTTON2'
 bindings[mod..'C']=bindings.C
 bindings[mod..'8']=bindings['8']
end
bindings.T=bindings['1']
bindings['SHIFT-R']='ACTIONBUTTON6'
main[1]=spell('Frostbolt','Fireball')
main[2]=spell('Ice Lance','Fireball')
main[3]=spell('Fire Blast')
main[4]=spell('Cone of Cold')
main[5]=spell('Blizzard')
main[6]=spell('Arcane Explosion')
main[7]=spell('Frost Nova')
main[8]=macro('Counterspell','#showtooltip Counterspell\n/stopcasting '..hostile..'\n/cast '..hostile..' Counterspell')
main[9]=spell('Evocation')
main[10]=macro('Blink','#showtooltip Blink\n/stopcasting\n/cast Blink')
main[12]=spell('Ice Barrier')
support[4]=friendly('Decurse','Remove Lesser Curse')
support[8]=macro('Polymorph','#showtooltip Polymorph\n/stopattack\n/cast '..hostile..' Polymorph')
selfbar[1]=macro('Ice Block','#showtooltip Ice Block\n/stopcasting\n/cast !Ice Block')
selfbar[2]=spell('Cold Snap')
for _,m in ipairs(FeralSetupMacros) do
 if m.name=='PvP Trinket' then selfbar[5]=macro('Trinket',m.body) end
 if m.name=='Set Focus' then selfbar[12]=macro('Focus',m.body) end
end
for i=6,7 do selfbar[i]=druid.fixed.selfbar[i] end
utility[1]=friendly('Intellect','Arcane Intellect')
utility[2]=spell('Ice Armor','Frost Armor')
for i=7,11 do utility[i]=druid.fixed.utility[i] end
FeralSetupMacros=macros
FeralSetupLayout={mage=true,edition='QE',name='Frost Mage Q/E',bindings=bindings,
 main={human=main},fixed={support=support,selfbar=selfbar,utility=utility}}
