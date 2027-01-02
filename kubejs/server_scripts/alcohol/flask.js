// Цепочка: чистый спирт -> три настойки -> Всефляга
ServerEvents.recipes(event => {
  const steep = (name, base, ingot) => event.custom({
    type: 'create:mixing',
    heat_requirement: 'superheated',
    ingredients: [{ type: 'neoforge:single', fluid: base, amount: 1000 },
      { item: ingot }, { item: ingot }, { item: ingot }, { item: ingot }],
    results: [{ id: `kubejs:${name}`, amount: 1000 }]
  }).id(`kubejs:alcohol/${name}`)

  steep('atm_tincture', 'kubejs:pure_spirit', 'allthemodium:allthemodium_ingot')
  steep('vibranium_tincture', 'kubejs:atm_tincture', 'allthemodium:vibranium_ingot')
  steep('unobtainium_tincture', 'kubejs:vibranium_tincture', 'allthemodium:unobtainium_ingot')

  // Розлив настоек по бутылкам
  ;['atm_tincture', 'vibranium_tincture', 'unobtainium_tincture'].forEach(name => {
    event.custom({
      type: 'create:filling',
      ingredients: [{ item: 'minecraft:glass_bottle' }, { type: 'neoforge:single', fluid: `kubejs:${name}`, amount: 250 }],
      results: [{ id: `kubejs:${name}_bottle` }]
    }).id(`kubejs:alcohol/${name}_bottle`)
  })

  const ai = name => ({ item: `alcohol_industry:${name}` })
  const wine = name => ({ item: `create_winery:${name}` })
  event.custom({
    type: 'create:mechanical_crafting',
    accept_mirrored: false,
    category: 'misc',
    key: {
      A: ai('vodka'), B: ai('whiskey'), C: ai('rum'), D: ai('tequila'), E: ai('beer'), F: ai('cider'), G: ai('apple_wine'),
      H: wine('merlot'), I: wine('cabernet_sauvignon'), J: wine('pinot_noir'), K: wine('bordeaux'), L: wine('zinfandel'),
      M: wine('chardonnay'), N: wine('riesling'), O: wine('champaign'), P: wine('rose'), Q: wine('cider'),
      T: { item: 'kubejs:unobtainium_tincture_bottle' }
    },
    pattern: ['TEFGT', 'ABTCD', 'HIJKL', 'MNOPQ', '  T  '],
    result: { count: 1, id: 'kubejs:all_booze_flask' }
  }).id('kubejs:alcohol/all_booze_flask')
})
