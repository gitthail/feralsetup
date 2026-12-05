"""Run with lupa available on PYTHONPATH; simulated WoW APIs only."""
from pathlib import Path
import sys
from lupa.lua51 import LuaRuntime
root = Path(__file__).resolve().parents[1]
addon = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'FeralSetup'
lua = LuaRuntime()
lua.execute('''
messages={}; SlashCmdList={}; playerLevel=19; class='DRUID'; faction='Alliance'
function print(s) table.insert(messages,s) end
function UnitClass() return 'Druid',class end
function UnitFactionGroup() return faction end
function UnitLevel() return playerLevel end
function CreateFrame()
 frame={}
 function frame:RegisterEvent(e) assert(e=='PLAYER_LEVEL_UP') end
 function frame:SetScript(e,f) assert(e=='OnEvent'); self.handler=f end
 return frame
end
function fire(level) messages={};frame.handler(frame,'PLAYER_LEVEL_UP',level) end
function joined() return table.concat(messages,'\n') end
'''.replace("'\n'", "'\\n'"))
for filename in (addon/'FeralSetup.toc').read_text().splitlines():
    if filename.endswith('.lua'):
        lua.execute((addon/filename).read_text())
g = lua.globals()
expected = {15:'Darkshore',19:'Darkshore',20:'Ashenvale',22:'Ashenvale',23:'Wetlands',24:'Wetlands',25:'Duskwood',26:'Duskwood',27:'Wetlands return',28:'Wetlands return',29:'Hillsbrad',30:'Hillsbrad',31:'Arathi',33:'Northern Stranglethorn',36:'Stranglethorn',38:'Riverglades',40:'Riverglades'}
for level, area in expected.items():
    g.fire(level)
    assert f'[YOU ARE HERE: {area}' in g.joined(), (level,g.joined())
    assert g.joined().count('[YOU ARE HERE:')==1
    assert ' -> ' in g.joined()
for level in (1,14,41,60):
    g.fire(level); assert g.joined()==''
g.fire(30); assert 'Travel Form' in g.joined() and 'ends at 30' not in g.joined()
# A stage spanning the low edge must appear even when its start is outside the window.
g.fire(29); result=g.joined()
assert 'Route 24-34' in result and 'Wetlands - Menethil' in result and 'Northern Stranglethorn' in result
assert 'Ashenvale - Maestra' not in result and 'Riverglades' not in result
g.fire(40); assert 'Route 35-40' in g.joined() and 'Northern Stranglethorn' in g.joined()
g.fire(20); assert 'Level 20' in g.joined() and 'Great Cat Spirit' in g.joined()
g.FeralSetupCharDB = lua.table_from({'sentinel':'preserved'})
g.SlashCmdList.FERALSETUP('guide off'); g.fire(24); assert g.joined()==''
assert g.FeralSetupCharDB.sentinel=='preserved'
g.playerLevel=24; g.SlashCmdList.FERALSETUP('guide'); assert 'Quests:' in g.joined() and 'Reminders: off' in g.joined()
g.SlashCmdList.FERALSETUP('guide on'); g.fire(24); assert 'Rake' in g.joined()
lua.execute("class='MAGE'"); g.fire(20); assert g.joined()==''
lua.execute("class='DRUID'; faction='Horde'"); g.fire(20); assert g.joined()==''
lua.execute("faction='Alliance'")
for level in (14,15,20,23,25,27,30,31,40,41):
    g.playerLevel=level; g.messages=lua.table(); g.SlashCmdList.FERALSETUP('guide'); assert g.joined()
print('PASS: all addon files load in Lua 5.1; route boundaries, event level, training, commands, character setting preservation, faction/class filtering, guide limits.')
