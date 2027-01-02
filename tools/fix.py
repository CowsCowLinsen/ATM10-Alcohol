def sub(p,a,b,n=1):
    s=open(p,encoding='utf-8').read(); assert s.count(a)==n,(p,a,s.count(a)); open(p,'w',encoding='utf-8').write(s.replace(a,b))
B='kubejs/server_scripts/alcohol/byproducts.js'
sub(B,"[fluid('kubejs:pure_spirit', 100)].concat(Array(8).fill(item('ae2:silicon'))),",
"""[fluid('kubejs:pure_spirit', 100),
      item('ae2:silicon'), item('ae2:silicon'), item('ae2:silicon'), item('ae2:silicon'),
      item('ae2:silicon'), item('ae2:silicon'), item('ae2:silicon'), item('ae2:silicon')],""")
sub(B,"item('minecraft:fermented_spider_eye')","item('minecraft:brown_mushroom')")
F='kubejs/server_scripts/alcohol/flask.js'
sub(F,"ingredients: [{ type: 'neoforge:single', fluid: base, amount: 1000 }].concat(Array(4).fill({ item: ingot })),",
"""ingredients: [{ type: 'neoforge:single', fluid: base, amount: 1000 },
      { item: ingot }, { item: ingot }, { item: ingot }, { item: ingot }],""")
sub(F,"  const ai = name","""  // Розлив настоек по бутылкам
  ;['atm_tincture', 'vibranium_tincture', 'unobtainium_tincture'].forEach(name => {
    event.custom({
      type: 'create:filling',
      ingredients: [{ item: 'minecraft:glass_bottle' }, { type: 'neoforge:single', fluid: `kubejs:${name}`, amount: 250 }],
      results: [{ id: `kubejs:${name}_bottle` }]
    }).id(`kubejs:alcohol/${name}_bottle`)
  })

  const ai = name""")
sub(F,"T: { item: 'kubejs:unobtainium_tincture_bucket' }","T: { item: 'kubejs:unobtainium_tincture_bottle' }")
sub(F,"pattern: [' EFG ', 'ABTCD', 'HIJKL', 'MNOPQ'],","pattern: ['TEFGT', 'ABTCD', 'HIJKL', 'MNOPQ', '  T  '],")
R='kubejs/startup_scripts/alcohol_flask.js'
sub(R,"""    .texture('minecraft:item/experience_bottle')
    .color(0xd152e3)
""","""    .texture('mekanism:item/canteen')
""")
sub(R,"  const TIME = 12000","""  const bottles = { atm_tincture: 0xd9a514, vibranium_tincture: 0x26c9a8, unobtainium_tincture: 0xd152e3 }
  Object.entries(bottles).forEach(([name, color]) => {
    event.create(`${name}_bottle`).texture('minecraft:item/honey_bottle').color(color).maxStackSize(16)
  })

  const TIME = 12000""")
sub('kubejs/client_scripts/alcohol_lang.js',"all_booze_flask: ['Всефляга', 'Allthebooze Flask']","""all_booze_flask: ['Всефляга', 'Allthebooze Flask'],
    atm_tincture_bottle: ['Бутылка настойки на всемодии', 'Bottle of Allthemodium Tincture'],
    vibranium_tincture_bottle: ['Бутылка настойки на вибрании', 'Bottle of Vibranium Tincture'],
    unobtainium_tincture_bottle: ['Бутылка настойки на анобтании', 'Bottle of Unobtainium Tincture']""")
Q='/home/claude/gen/q.py'
sub(Q,"1 приготовленный паучий глаз.","1 коричневый гриб.")
sub(Q,"1 fermented spider eye.","1 brown mushroom.")
sub(Q,"f'kubejs:{key}_bucket',[dep]","f'kubejs:{key}_bottle',[dep]")
sub(Q,"[f'&cПерегретый&r миксер: 1000 mB {base_ru} и &e4 слитка&r.']","[f'&cПерегретый&r миксер: 1000 mB {base_ru} и &e4 слитка&r.','Разлейте носиком: &e250 mB&r на бутылку.']")
sub(Q,"[f'&cSuperheated&r Mixer: 1000 mB {base_en} and &e4 ingots&r.']","[f'&cSuperheated&r Mixer: 1000 mB {base_en} and &e4 ingots&r.','Bottle it with a Spout, &e250 mB&r each.']")
sub(Q,"все 17 напитков и ведро настойки на анобтании.","все 17 напитков и &e4 бутылки&r настойки на анобтании.")
sub(Q,"all 17 drinks and a bucket of Unobtainium tincture.","all 17 drinks and &e4 bottles&r of Unobtainium tincture.")
