import json,glob,re,os
IE='immersiveengineering:ethanol'; recipes={}
def load(root,rel):
    f=glob.glob(f'/home/claude/{root}/**/recipe/{rel}.json',recursive=True)[0]; return json.load(open(f))
for n in ['oil/distillation/ethanol_from_sugar','oil/chemical_reactor/raw_biodiesel_to_biodiesel','oil/chemical_reactor/ethylene_to_ethanol',
          'oil/chemical_reactor/ethanol_to_diethyl_ether','oil/chemical_reactor/ethanol_to_ethylene','oil/chemical_reactor/plant_oil_to_raw_biodiesel','oil/chemical_reactor/ethanol_to_butadiene']:
    d=load('mi_t',n); d.pop('neoforge:conditions',None)
    for k,v in d.items():
        if k in ('fluid_inputs','fluid_outputs'):
            for x in (v if isinstance(v,list) else [v]):
                if x.get('fluid')=='modern_industrialization:ethanol':
                    if k=='fluid_inputs': del x['fluid']; x['tag']='c:ethanol'
                    else: x['fluid']=IE
    recipes['modern_industrialization:'+n]=d
for src in ['potato','poisonous_potato','sweet_berries','apple','sugar','melon']:
    d=load('pnc_t','thermo_plant/ethanol_from_'+src); d['outputs']['fluid_output']['id']=IE
    recipes['pneumaticcraft:thermo_plant/ethanol_from_'+src]=d
js=['// Единый этанол: всё производство выдаёт этанол Immersive Engineering, все машины берут c:ethanol','',
"ServerEvents.tags('fluid', event => {",
"  event.add('c:ethanol', 'mekanismgenerators:bioethanol')",
"  ;['immersiveengineering:ethanol', 'modern_industrialization:ethanol', 'pneumaticcraft:ethanol']",
"    .forEach(id => event.add('c:bioethanol', id))","})",'','const UNIFIED_ETHANOL = {']
js+=[f'  {json.dumps(k)}: {json.dumps(v,separators=(",",":"))},' for k,v in recipes.items()]
js+=['}','','ServerEvents.recipes(event => {','  Object.entries(UNIFIED_ETHANOL).forEach(([id, recipe]) => {','    event.remove({ id: id })',
"    event.custom(recipe).id(`kubejs:ethanol/${id.replace(':', '/')}`)",'  })','})','']
open('/home/claude/out/kubejs/server_scripts/alcohol/ethanol.js','w').write('\n'.join(js))
# квест PneumaticCraft: засчитывать любой этанол
p='config/ftbquests/quests/chapters/pneumaticcraft.snbt'
s=open('/home/claude/atm/'+p,'rb').read()
old=b'item: { count: 1, id: "pneumaticcraft:ethanol_bucket" }'; assert s.count(old)==1
new=b'item: { components: { "ftbfiltersystem:filter": "or(item(immersiveengineering:ethanol_bucket)item(pneumaticcraft:ethanol_bucket))" }, count: 1, id: "ftbfiltersystem:smart_filter" }'
os.makedirs(os.path.dirname('/home/claude/out/'+p),exist_ok=True); open('/home/claude/out/'+p,'wb').write(s.replace(old,new))
q='/home/claude/gen/q.py'; t=open(q,encoding='utf-8').read(); assert "'one_ethanol'" not in t
add=r'''
add('one_ethanol',14,0,None,['ethanol'],T('&aОдин этанол на всех&r','Конец ведёрного зоопарка.',['Immersive Engineering, Modern Industrialization и PneumaticCraft теперь производят &eодин и тот же этанол&r.','Его принимают машины всех трёх модов и биогенератор Mekanism.','Биоэтанол Create Crafts & Additions остался отдельным топливом.','','&7&oТри мода договорились. Дипломаты в шоке.&r']),'&aOne Ethanol to Rule Them&r','The end of the bucket zoo.',['Immersive Engineering, Modern Industrialization and PneumaticCraft now produce &ethe same ethanol&r.','Machines of all three accept it, and so does the Mekanism Bio-Generator.','Create Crafts & Additions bioethanol stays a separate fuel.','','&7&oThree mods agreed. Diplomats are stunned.&r'])),icon='immersiveengineering:ethanol_bucket')
'''
add=add.replace("'&7&oThree mods agreed. Diplomats are stunned.&r'])),","'&7&oThree mods agreed. Diplomats are stunned.&r']),")
t=t.replace('\n# --- writing ---',add+'\n# --- writing ---'); open(q,'w',encoding='utf-8').write(t)
print('recipes',len(recipes))
