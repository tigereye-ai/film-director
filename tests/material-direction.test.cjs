// Run: node tests/material-direction.test.cjs
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const html = fs.readFileSync(path.join(__dirname,'../assets/Film_Settings.html'), 'utf8');
const code = html.match(/<script>([\s\S]*?)<\/script>/)[1];
new vm.Script(code); // entire inline script syntax
const values = new Map();
const nodes = new Map();
function byId(id) {
  if (!nodes.has(id)) nodes.set(id,{hidden:false,parentElement:{hidden:false},textContent:'',get value(){return values.get(id)||''}});
  return nodes.get(id);
}
const context = vm.createContext({byId, isMixed:()=>false});
const start = code.indexOf("const ask = ");
const end = code.indexOf("for (const [id, choices] of Object.entries(creative))");
const labelStart = code.indexOf("const labels = ");
const labelEnd = code.indexOf("const edited = ");
const composeStart = code.indexOf("function compose(");
const composeEnd = code.indexOf("function update()",composeStart);
vm.runInContext(code.slice(start,end)+code.slice(labelStart,labelEnd)+code.slice(composeStart,composeEnd),context);
const compose=()=>vm.runInContext("compose('動画まで','Magi V2、1080p、30秒、16:9、音声付き','音声付き')",context);
assert.match(html, /<select id="material"><\/select>/);
assert.match(html, /<textarea id="materialNotes"/);
values.set('material','指定なし');
assert.doesNotMatch(compose(),/質感プリセット|material-direction\.md/);
values.set('material','工業製品・サイバーパンク実写');
values.set('materialNotes','切削チタン・矩形照明');
assert.match(compose(),/質感プリセットは工業製品・サイバーパンク実写/);
assert.match(compose(),/素材・照明・反射・微細構造】切削チタン・矩形照明/);
assert.match(compose(),/material-direction\.md/);
context.isMixed=()=>true;
values.clear();
assert.doesNotMatch(compose(),/質感プリセット|material-direction\.md/);
values.set('material','既存画風を維持');
assert.match(compose(),/質感プリセットは既存画風を維持/);
values.clear(); values.set('materialNotes','肌の毛穴と縫い目');
assert.match(compose(),/素材・照明・反射・微細構造】肌の毛穴と縫い目/);
assert.match(compose(),/material-direction\.md/);
assert.doesNotMatch(compose(),/質感プリセットは/);
assert.match(compose(),/Magi V2、1080p、30秒、16:9、音声付き/);
console.log('PASS: material preset, custom notes, mixed omission, style preservation, original output settings, JavaScript syntax');
