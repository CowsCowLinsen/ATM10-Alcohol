// Переработка виноградного жмыха: граппа, масло, биотопливо
ServerEvents.tags('fluid', event => {
  // Граппа крепкая: идёт в этанол, ректификат и горелку вместе с остальными
  event.add('kubejs:strong_alcohol', 'kubejs:grappa')
})

ServerEvents.recipes(event => {
  const pomace = { tag: 'create_winery:grape_pomaces' }
  const water = { type: 'neoforge:single', fluid: 'minecraft:water', amount: 500 }

  event.custom({
    type: 'create:mixing',
    heat_requirement: 'heated',
    ingredients: [water, pomace, pomace, pomace, pomace],
    results: [{ id: 'kubejs:grappa', amount: 500 }]
  }).id('kubejs:alcohol/grappa')

  event.custom({
    type: 'create:filling',
    ingredients: [{ item: 'minecraft:glass_bottle' }, { type: 'neoforge:single', fluid: 'kubejs:grappa', amount: 250 }],
    results: [{ id: 'kubejs:grappa_bottle' }]
  }).id('kubejs:alcohol/grappa_bottle')

  // Масло из косточек: растительное масло IE для биодизеля
  event.custom({
    type: 'create:compacting',
    ingredients: [pomace, pomace, pomace, pomace],
    results: [{ id: 'immersiveengineering:plantoil', amount: 250 }]
  }).id('kubejs:alcohol/grape_seed_oil')

  event.custom({
    type: 'create:milling',
    ingredients: [pomace],
    processing_time: 150,
    results: [{ id: 'mekanism:bio_fuel' }]
  }).id('kubejs:alcohol/pomace_bio_fuel')
})
