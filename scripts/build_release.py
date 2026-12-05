"""Generate the HTML guide and one-folder install ZIP. Requires lupa."""
from pathlib import Path
import argparse
import html
import json
import re
import zipfile
from lupa.lua51 import LuaRuntime
ROOT=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--addon-dir',type=Path,default=ROOT/'FeralSetup')
parser.add_argument('--guide-output',type=Path,default=ROOT/'docs/Guide.html')
parser.add_argument('--zip-output',type=Path,default=ROOT/'FeralSetup.zip')
args=parser.parse_args()
ADDON=args.addon_dir.resolve()
lua=LuaRuntime()
for f in ['Data.lua','Layout.lua']:lua.execute((ADDON/f).read_text())
def native(x):
 if hasattr(x,'items'):
  data={k:native(v) for k,v in x.items()}
  if data and all(isinstance(k,int) for k in data):return [data[i] for i in range(1,len(data)+1)]
  return data
 return x
layout=native(lua.globals().FeralSetupLayout)
defaults=native(lua.globals().FeralSetupDefaults)
macros=native(lua.globals().FeralSetupMacros)
unlearned=native(lua.globals().FeralSetupUnlearnedMacros)
version=re.search(r'^## Version: (.+)$',(ADDON/'FeralSetup.toc').read_text(),re.M)[1]
def rows(data):return ''.join('<tr>'+''.join('<td>'+html.escape(str(c))+'</td>' for c in row)+'</tr>' for row in data)
def label(entry):return entry.get('name','—')
edition=layout['edition']
assert edition=='QE'
control,charge=('1','2')
def combat_rows():
 keys=(['Q','E','SHIFT-Q','SHIFT-E','1','2','3','4'])+['R','ALT-R','Z','SHIFT-W','6','B','J','ALT-S']
 result=[]
 for key in keys:
  action=layout['bindings'][key]
  if action.startswith('ACTIONBUTTON'):
   i=int(action[len('ACTIONBUTTON'):])-1
   cat=label(layout['main']['cat'][i]);stealth=cat
   if cat=='Cat Rear':cat,stealth='Shred','Ravage if learned; otherwise Shred'
   if cat=='Cat Q':cat,stealth='Dash','Pounce if learned; otherwise Dash'
   if cat=='Prowl':cat,stealth='Prowl ON','Prowl OFF'
   row=[cat,stealth,label(layout['main']['bear'][i]),label(layout['main']['human'][i])]
   if cat=='Form Resource':row=['Shifting Power','Shifting Power','Enrage','Innervate (self)']
  else:
   fixed_actions={'MULTIACTIONBAR1BUTTON9':'Faerie Fire','MULTIACTIONBAR3BUTTON12':'Faerie Fire','MULTIACTIONBAR2BUTTON5':'PvP trinket (slot 13)'}
   row=[fixed_actions[action]]*4
  result.append([key.replace('SHIFT-','Shift+').replace('ALT-','Cmd/Alt+')]+row)
 return rows(result)
support=[['F','Rejuvenation','Friendly hover → friendly target → self only in human; Cmd/Alt always self'],['G','Regrowth','Friendly hover → friendly target → self only in human; Cmd/Alt always self'],['5','Healing Touch','Friendly hover → friendly target → self only in human; Cmd/Alt always self'],['C','Remove Curse','Friendly mouseover → friendly target → self'],['V','Cure / Abolish Poison','Friendly mouseover → friendly target → self'],['Y','Innervate','Friendly mouseover → friendly target → self'],[('Shift+W / Z / 4'),'Faerie Fire',('Hostile mouseover → hostile target. Shift+Z or Shift+4 = focus; Shift+W never selects focus')],['T','Roots','Hostile mouseover → hostile target; Shift = focus'],['X','Hibernate','Hostile mouseover → hostile target; Shift = focus'],['U','Rebirth','Dead friendly mouseover → dead friendly target'],['7','Moonfire','Hostile mouseover → hostile target'],['K','Tranquility','Normal cast; no forced form cancellation']]
utility=[['Shift+D','Toggle native damage meter','', ''],['Cmd/Alt+D','Barkskin (damage protection)','8','Mark of the Wild'],['Cmd/Alt+E',"Nature’s Grasp (escape)",'9','Thorns'],['Cmd/Alt+3','Shadowmeld','0','Gift of the Wild'],['Cmd/Alt+4',"Elune’s Light",'−','Revive'],[('3 / Cmd/Alt+X'),'PvP trinket (equipped slot 13)','=','Teleport: Moonglade'],['Cmd/Alt+Z','Healing-potion slot','O','Track Humanoids'],['Cmd/Alt+B','Healthstone slot','P','Bandage slot'],['[ / ]','Food / drink slots','Backslash','Mount slot'],['Cmd/Alt+S','Frenzied Regeneration (Bear sustain)','Cmd/Alt+R','Shifting Power / Enrage / self-Innervate'],['L','Mana-potion slot','','']]
forms=[['Wheel up / down','Enter Cat / Bear; do nothing if already in that form'],['Cmd/Alt+wheel up / down','Deliberately re-shift Cat / Bear, including from the same form'],['Middle-click','Aquatic while swimming; Travel outdoors on land'],['H','Leave form, stop casting and attacking'],['Shift+Space','Set focus: living mouseover, otherwise living target'],['Cmd/Alt+Shift+Space','Clear focus'],['W/S · A/D','Forward/back · strafe left/right'],['Space · Tab','Jump · target nearest enemy'],['Page Up / Page Down','Zoom in / out']]
commands=[['/fs setup',"Install this package's fixed bindings, macros, human page and fixed bars. Start human on page 1, then apply Cat/Bear with /fs form."],['/fs form','Apply and verify package bindings, then place the current form page; reuse existing macro bodies. Repairs missing resource keys. Required in Cat and Bear after installing/replacing a package.'],['/fs targeting','Refresh explicit mouseover macros/settings and the fixed bindings. Keeps bars; does not migrate old slot ordering.'],['/fs bindings','Reapply this package’s one key map, preserving bars and existing macro bodies.'],['/fs update','Replace/create guide macros; detect learned form numbers, poison upgrade and stealth openers. Run after learning Ravage/Pounce. No bar/binding changes.'],['/fs install','Same macro-only operation as update.'],['/fs save','Record a recovery snapshot and reload to persist it.'],['/fs restore','Restore saved bindings, actions and referenced macros. Follow with /reload.'],['/fs undo','Restore original pre-setup snapshot. Follow with /reload.'],['/fs status','Package edition, form pages, targeting settings and currently learned stealth openers.'],['/fs items','Read-only report of actual preserved item-slot contents, including empty slots, wrong action types and unverified custom macros/mounts.'],['/fs guide','Route from five levels below to five above, current stop highlighted, quests and training through 40.'],['/fs guide off','Disable automatic level-up reminders for this character.'],['/fs guide on','Enable automatic level-up reminders again.']]
# Read route checkpoints directly from the addon; keep recommendations in one place.
level=(ADDON/'Leveling.lua').read_text()
route=re.findall(r"\{level=(\d+),area=([^\n]+),",level)
route_rows=[]
for i,(start,quoted) in enumerate(route):
 area=lua.eval(quoted)
 end=int(route[i+1][0])-1 if i+1<len(route) else 40
 route_rows.append([str(start)+'–'+str(end),area])
# Share the Lua route data with the offline guide instead of maintaining two routes.
route_body=re.search(r'local route=(\{.*?\})\s*local training=',level,re.S)[1]
route_data=native(lua.eval(route_body))
leveling_path=ROOT/'docs/Leveling.html'
leveling_html=leveling_path.read_text()
leveling_html=re.sub(r'// ROUTE_DATA_START.*?// ROUTE_DATA_END',lambda _: '// ROUTE_DATA_START\nconst routeData='+json.dumps(route_data).replace('<','\\u003c')+';\n// ROUTE_DATA_END',leveling_html,flags=re.S)
leveling_path.write_text(leveling_html)
macro_rows=''.join('<details id="macro-'+str(i)+'"><summary>'+html.escape(m['name'])+'</summary><pre>'+html.escape(re.sub(r'\{\{(\w+)\}\}',lambda m:defaults.get(m[1],''),unlearned.get(m['name'],m['body'])))+'</pre><button onclick="copyMacro('+str(i)+',this)">Copy macro</button></details>' for i,m in enumerate(macros))
files={'FeralSetup/'+p.name:p.read_text() for p in sorted(ADDON.iterdir()) if p.suffix in ('.lua','.toc','.txt','.xml')}
files['FeralSetup/Leveling.html']=(ROOT/'docs/Leveling.html').read_text()
def jsjson(obj):return json.dumps(obj,ensure_ascii=True).replace('<','\\u003c')
values={'VERSION':version,'EDITION':edition,'COMBAT_ROWS':combat_rows(),'CONTROL_KEY':control,'CHARGE_KEY':charge,'ATTACK_SUMMARY':('Cat: Q/E = Claw/Rake builders; Shift+Q/E = Bite/Rip finishers. Bear: Q Maul, E Swipe, Shift+Q Primal Bite, Shift+E Lacerate. Human: Q Moonfire, E Wrath, Shift+Q Starfire, Shift+E Hurricane.'),'SECONDARY_NOTE':('Shift+Q/E are Cat finishers. Shift+1/2 focus the controls. 3 uses the PvP trinket in equipped slot 13; 4 is Faerie Fire and Shift+4 targets focus. T/X remain Roots/Hibernate; Shift+3 is unassigned.'),'SUPPORT_ROWS':rows(support),'UTILITY_ROWS':rows(utility),'FORM_ROWS':rows(forms),'COMMAND_ROWS':rows(commands),'ROUTE_ROWS':rows(route_rows),'MACRO_ROWS':macro_rows,'DATA_JSON':jsjson({'defaults':defaults,'macros':macros,'unlearned':unlearned}),'FILES_JSON':jsjson(files),'ZIP_JS':(ROOT/'scripts/zip_store.js').read_text(),'CAT':defaults['cat'],'BEAR':defaults['bear'],'AQUATIC':defaults['aquatic'],'TRAVEL':defaults['travel']}
template=(ROOT/'scripts/guide_template.html').read_text()
guide=re.sub(r'\{\{([A-Z_]+)\}\}',lambda m:values[m[1]],template)
args.guide_output.parent.mkdir(parents=True,exist_ok=True)
args.guide_output.write_text(guide)
(ADDON/'Guide.html').write_text(guide)
(ADDON/'Leveling.html').write_text(leveling_html)
files['FeralSetup/Guide.html']=guide
args.zip_output.parent.mkdir(parents=True,exist_ok=True)
with zipfile.ZipFile(args.zip_output,'w',zipfile.ZIP_DEFLATED) as z:
 for path,content in sorted(files.items()):
  info=zipfile.ZipInfo(path,(2026,1,1,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED;info.external_attr=0o644<<16
  z.writestr(info,content.encode())
with zipfile.ZipFile(args.zip_output) as z:
 assert z.testzip() is None
 assert {p.split('/')[0] for p in z.namelist()}=={'FeralSetup'}
 assert 'FeralSetup/FeralSetup.toc' in z.namelist()
 for path,content in files.items():assert z.read(path).decode()==content
print(f'Built {edition} v{version}: {args.guide_output} and {args.zip_output}; {len(files)} files in one FeralSetup folder.')
