// Script and archive checks only; this is not a visual browser test.
const fs=require('fs'),vm=require('vm'),path=require('path'),assert=require('assert');
const root=path.resolve(__dirname,'..');
const html=fs.readFileSync(process.argv[3]||path.join(root,'docs/Guide.html'),'utf8');
assert(!html.includes('Switch between number-key and Q/E attacks'));
assert(html.includes('Rebuild all three pages once'));
assert(!html.includes('/fs setup b'));
const combat=html.match(/<section id="combat">([\s\S]*?)<\/section>/)[1];
assert(combat.includes('QE ·'));
const attackKey='Q';
assert(combat.includes(`<td>${attackKey}</td><td>Claw</td><td>Claw</td><td>Maul</td><td>Moonfire</td>`));
if(attackKey==='Q'){
 assert(combat.includes('<td>E</td><td>Rake</td><td>Rake</td><td>Swipe</td><td>Wrath</td>'));
 assert(combat.includes('<td>Shift+Q</td><td>Ferocious Bite</td><td>Ferocious Bite</td><td>Primal Bite</td><td>Starfire</td>'));
 assert(combat.includes('<td>3</td><td>PvP trinket (slot 13)</td>'));
 assert(combat.includes('<td>4</td><td>Faerie Fire</td>'));
}
assert(combat.includes('<td>Cmd/Alt+R</td><td>Shifting Power</td><td>Shifting Power</td><td>Enrage</td><td>Innervate (self)</td>'));
assert(combat.includes('main bar button 9')&&combat.includes('right-bar button 12'));
assert(html.includes('/fs items'));
const script=[...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
assert.equal(script.length,1);
const ids=new Set([...html.matchAll(/\bid="([^"]+)"/g)].map(m=>m[1]));
for(const m of html.matchAll(/href="#([^"]+)"/g))assert(ids.has(m[1]),m[1]);
const nodes={};
for(const id of ids){const pre={textContent:''},button={disabled:false};nodes[id]={value:'',textContent:'',hidden:false,addEventListener(){},querySelector(s){return s==='pre'?pre:button}};}
Object.assign(nodes.cat,{value:'3'});Object.assign(nodes.bear,{value:'1'});Object.assign(nodes.aquatic,{value:'2'});Object.assign(nodes.travel,{value:'4'});Object.assign(nodes.bearSpell,{value:'Bear Form'});Object.assign(nodes.poison,{value:'Cure Poison'});
let archive;
const sandbox={TextEncoder,Uint8Array,Uint32Array,Blob,setTimeout(){},URL:{createObjectURL(blob){archive=blob;return 'blob:test'},revokeObjectURL(){}},document:{documentElement:{outerHTML:html.replace(/^<!doctype html>\s*/i,'')},getElementById(id){assert(nodes[id],id);return nodes[id]},createElement(){return {click(){}}}},navigator:{}};
vm.createContext(sandbox);vm.runInContext(script[0],sandbox);
assert(nodes['macro-status'].textContent.includes('34 macros'));
nodes.search.value='Faerie Fire';vm.runInContext('renderMacros()',sandbox);
const visible=Object.keys(nodes).filter(k=>/^macro-\d+$/.test(k)&&!nodes[k].hidden);assert.equal(visible.length,2);
assert(nodes[visible[0]].querySelector('pre').textContent.includes('@mouseover,harm,nodead'));
assert(nodes[visible[0]].querySelector('pre').textContent.includes('Faerie Fire'));
nodes.cat.value='2';nodes.search.value='Prowl';vm.runInContext('renderMacros()',sandbox);
assert(Object.keys(nodes).filter(k=>/^macro-\d+$/.test(k)).some(k=>nodes[k].querySelector('pre').textContent.includes('[form:2] Prowl')));
// Manual preview must match the addon's learned/unlearned choices.
const rear=Object.keys(nodes).find(k=>/^macro-\d+$/.test(k)&&nodes[k].querySelector('pre').textContent.includes('#showtooltip Shred'));
assert(rear);
nodes.hasRavage.value='yes';nodes.hasPounce.value='yes';vm.runInContext('renderMacros()',sandbox);
assert(nodes[rear].querySelector('pre').textContent.includes('Ravage'));
nodes.hasRavage.value='no';nodes.hasPounce.value='no';vm.runInContext('renderMacros()',sandbox);
assert(!nodes[rear].querySelector('pre').textContent.includes('Ravage'));
vm.runInContext('downloadBundle()',sandbox);
(async()=>{fs.writeFileSync(process.argv[2]||'/tmp/feral-guide-download.zip',Buffer.from(await archive.arrayBuffer()));console.log('PASS: guide scripts, anchors, search, form configuration, macro limits display and offline ZIP generation.');})();
