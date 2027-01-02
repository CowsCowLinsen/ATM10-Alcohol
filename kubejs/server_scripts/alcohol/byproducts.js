// Отходы производства и чистый спирт
ServerEvents.recipes(event => {
  const fluid = (id, amount) => ({ type: 'neoforge:single', fluid: id, amount: amount })
  const tag = (name, amount) => ({ type: 'neoforge:tag', tag: name, amount: amount })
  const item = id => ({ item: id })
  const out = (id, amount) => ({ id: id, amount: amount })
  const stack = (id, count) => ({ id: id, count: count })
  const mix = (name, ingredients, results, heat) => {
    const recipe = { type: 'create:mixing', ingredients: ingredients, results: results }
    if (heat) recipe.heat_requirement = heat
    event.custom(recipe).id(`kubejs:alcohol/${name}`)
  }

  // Барда: остаётся после алкогольной базы
  event.remove({ id: 'alcohol_industry:mixing/alcohol_base_mixing' })
  const sugar = item('minecraft:sugar')
  mix('alcohol_base',
    [fluid('minecraft:water', 1000), sugar, sugar, sugar, sugar, sugar,
      item('minecraft:sweet_berries'), item('minecraft:sweet_berries'), item('minecraft:brown_mushroom')],
    [out('alcohol_industry:alcohol_base_fluid', 750), out('kubejs:stillage', 250)], 'heated')
  mix('stillage_bone_meal', [fluid('kubejs:stillage', 500)], [stack('minecraft:bone_meal', 3)])
  mix('stillage_bio_fuel', [fluid('kubejs:stillage', 500), item('minecraft:wheat_seeds')], [stack('mekanism:bio_fuel', 2)], 'heated')

  // Чистый спирт: двойная перегонка. Уголь служит фильтром
  mix('rectified_spirit', [tag('kubejs:strong_alcohol', 1000), item('minecraft:charcoal')],
    [out('kubejs:rectified_spirit', 500), out('kubejs:fusel_oil', 100)], 'heated')
  mix('pure_spirit', [fluid('kubejs:rectified_spirit', 500)],
    [out('kubejs:pure_spirit', 250), out('kubejs:fusel_oil', 50)], 'superheated')

  // Сивушное масло: смазка, каучук, смола, лак
  mix('machine_grease', [fluid('kubejs:fusel_oil', 250), item('minecraft:slime_ball')], [stack('kubejs:machine_grease', 2)])
  mix('synthetic_rubber', [fluid('kubejs:fusel_oil', 250), item('minecraft:dried_kelp'), item('minecraft:dried_kelp')],
    [stack('kubejs:synthetic_rubber', 2)], 'heated')
  mix('phenolic_resin', [fluid('kubejs:fusel_oil', 500)], [out('immersiveengineering:phenolic_resin', 250)], 'heated')
  event.custom({
    type: 'create:filling',
    ingredients: [item('minecraft:white_wool'), fluid('kubejs:fusel_oil', 50)],
    results: [stack('aeronautics:white_envelope', 4)]
  }).id('kubejs:alcohol/lacquered_envelope')
  event.shaped('4x create:belt_connector', ['RRR'], { R: 'kubejs:synthetic_rubber' }).id('kubejs:alcohol/rubber_belt')

  // Подшипнику пропеллера нужна смазка
  event.remove({ id: 'aeronautics:propeller_bearing' })
  event.shaped('aeronautics:propeller_bearing', [' A ', 'GSG', ' B '], {
    A: '#minecraft:wooden_slabs', S: '#c:plates/iron', B: 'create:brass_casing', G: 'kubejs:machine_grease'
  }).id('kubejs:alcohol/propeller_bearing')

  // Чистый кремний для плат AE2
  mix('pure_silicon',
    [fluid('kubejs:pure_spirit', 100),
      item('ae2:silicon'), item('ae2:silicon'), item('ae2:silicon'), item('ae2:silicon'),
      item('ae2:silicon'), item('ae2:silicon'), item('ae2:silicon'), item('ae2:silicon')],
    [stack('kubejs:pure_silicon', 8)])
  event.remove({ output: 'ae2:printed_silicon' })
  event.custom({
    type: 'ae2:inscriber',
    ingredients: { top: item('ae2:silicon_press'), middle: item('kubejs:pure_silicon') },
    mode: 'inscribe',
    result: stack('ae2:printed_silicon', 1)
  }).id('kubejs:alcohol/printed_silicon')

  // Химия: дегидратация спирта даёт этен для Mekanism
  mix('ethene', [fluid('kubejs:pure_spirit', 250)], [out('mekanism:ethene', 500)], 'heated')
})
