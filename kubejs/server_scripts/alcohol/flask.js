// Цепочка: чистый спирт -> три настойки -> Всефляга
ServerEvents.recipes(event => {
  const steep = (name, base, ingot) => event.custom({
    type: 'create:mixing',
    heat_requirement: 'superheated',
    ingredients: [{ type: 'neoforge:single', fluid: base, amount: 1000 }].concat(Array(4).fill({ item: ingot })),
    results: [{ id: `kubejs:${name}`, amount: 1000 }]
  }).id(`kubejs:alcohol/${name}`)

  steep('atm_tincture', 'kubejs:pure_spirit', 'allthemodium:allthemodium_ingot')
  steep('vibranium_tincture', 'kubejs:atm_tincture', 'allthemodium:vibranium_ingot')
  steep('unobtainium_tincture', 'kubejs:vibranium_tincture', 'allthemodium:unobtainium_ingot')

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
      T: { item: 'kubejs:unobtainium_tincture_bucket' }
    },
    pattern: [' EFG ', 'ABTCD', 'HIJKL', 'MNOPQ'],
    result: { count: 1, id: 'kubejs:all_booze_flask' }
  }).id('kubejs:alcohol/all_booze_flask')
})
