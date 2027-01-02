// Новые ветки побочных продуктов
ServerEvents.recipes(event => {
  const fluid = (id, amount) => ({ type: 'neoforge:single', fluid: id, amount: amount })
  const mix = (name, ingredients, results, heat) => {
    const recipe = { type: 'create:mixing', ingredients: ingredients, results: results }
    if (heat) recipe.heat_requirement = heat
    event.custom(recipe).id(`kubejs:alcohol/${name}`)
  }

  // Сивушное масло -> технические смазки
  mix('pnc_lubricant', [fluid('kubejs:fusel_oil', 500), { item: 'minecraft:redstone' }],
    [{ id: 'pneumaticcraft:lubricant', amount: 250 }], 'heated')
  mix('mi_lubricant', [fluid('kubejs:fusel_oil', 500), { item: 'minecraft:clay_ball' }],
    [{ id: 'modern_industrialization:lubricant', amount: 250 }], 'heated')

  // Барда -> органический компост Farmer's Delight
  mix('stillage_compost', [fluid('kubejs:stillage', 500), { item: 'minecraft:dirt' }],
    [{ id: 'farmersdelight:organic_compost' }])

  // Сивушное масло как дешёвое топливо горелки (вдвое слабее крепкого алкоголя)
  event.custom({
    type: 'createaddition:liquid_burning',
    ingredients: [fluid('kubejs:fusel_oil', 1000)],
    results: [],
    burn_time: 4000
  }).id('kubejs:alcohol/burn_fusel')
})
