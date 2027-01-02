const fs=require('fs'), vm=require('vm'); const ids=[], chain=()=>new Proxy(function(){},{get:()=>(...a)=>chain(),apply:()=>chain()})
const recipes={remove(){},custom(j){JSON.stringify(j);return{id:i=>ids.push(i)}},shaped(){return{id:i=>ids.push(i)}}}
const reg={create:()=>chain()}, misc={add(){}}
const g={StartupEvents:{registry:(t,f)=>f(reg)},ClientEvents:{lang:(l,f)=>f(misc)},ServerEvents:{recipes:f=>f(recipes),tags:(t,f)=>f(misc)}}
for(const f of ['startup_scripts/alcohol_registry.js','client_scripts/alcohol_lang.js','server_scripts/alcohol/byproducts.js','server_scripts/alcohol/production.js','server_scripts/alcohol/bottling.js','server_scripts/alcohol/waste.js','server_scripts/alcohol/pomace.js','startup_scripts/alcohol_pomace.js','server_scripts/alcohol/ethanol.js','startup_scripts/alcohol_flask.js','server_scripts/alcohol/flask.js','startup_scripts/alcohol_brine.js'])
  vm.runInNewContext(fs.readFileSync('kubejs/'+f,'utf8'),{...g})
const d=ids.filter((x,i)=>ids.indexOf(x)!==i); console.log('OK recipes',ids.length,'duplicate ids',d)
