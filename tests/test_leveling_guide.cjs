// Verify the offline route selector, including overlapping stages and coverage limits.
const fs=require('fs'),vm=require('vm'),assert=require('assert');
const html=fs.readFileSync('docs/Leveling.html','utf8');
function element(){return {children:[],value:'',textContent:'',className:'',replaceChildren(){this.children=[]},appendChild(x){this.children.push(x)},addEventListener(){}}}
const nodes={};for(const m of html.matchAll(/id="([^"]+)"/g))nodes[m[1]]=element();
assert(html.includes('step="1" value="31"'));
nodes['route-level'].value='31';
for(const id of ['sale','cost','qty','cut','fees','minutes'])nodes[id].value='1';
const context={document:{getElementById(id){assert(nodes[id],id);return nodes[id]},createElement:element,querySelectorAll(){return []}}};
vm.createContext(context);for(const m of html.matchAll(/<script>([\s\S]*?)<\/script>/g))vm.runInContext(m[1],context);
const text=()=>nodes['route-window'].children.map(x=>x.textContent).join(' ');
for(let level=15;level<=40;level++){
 nodes['route-level'].value=String(level);vm.runInContext('renderRoute()',context);
 assert.equal(nodes['route-window'].children.filter(x=>x.className.includes('route-current')).length,1);
 assert.equal(nodes['route-table'].children.filter(x=>x.className==='route-current').length,1);
}
nodes['route-level'].value='29';vm.runInContext('renderRoute()',context);
assert(text().includes('Wetlands - Menethil'));assert(text().includes('[YOU ARE HERE: Hillsbrad'));
assert(text().includes('Northern Stranglethorn'));assert(!text().includes('Riverglades'));
nodes['route-level'].value='40';vm.runInContext('renderRoute()',context);
assert(text().includes('Northern Stranglethorn'));assert(text().includes('[YOU ARE HERE: Riverglades'));
for(const value of ['',14,41,29.5,'bad']){
 nodes['route-level'].value=String(value);vm.runInContext('renderRoute()',context);
 assert.equal(nodes['route-window'].children.length,0);assert(nodes['route-window-label'].textContent.includes('Enter'));
}
console.log('PASS: offline route selector 15–40, ±5 overlap, current marker and invalid levels.');
