// Алкоголь в производстве. ATM10 Aeronautics 0.8.0, KubeJS 2101 (1.21.1), Create 6.0.10

const STRONG = ['vodka', 'whiskey', 'rum', 'tequila']
const WEAK = ['beer', 'cider', 'apple_wine']

ServerEvents.tags('fluid', event => {
  STRONG.forEach(name => event.add('kubejs:strong_alcohol', `alcohol_industry:${name}`))
  WEAK.forEach(name => event.add('kubejs:weak_alcohol', `alcohol_industry:${name}`))
})

ServerEvents.recipes(event => {
  const fluid = (tag, amount) => ({ type: 'neoforge:tag', tag: tag, amount: amount })
  const fluidId = (id, amount) => ({ type: 'neoforge:single', fluid: id, amount: amount })

  // 1. Точный механизм: шестерни промываются водкой (50 mB × 5 циклов = 250 mB)
  event.remove({ id: 'create:sequenced_assembly/precision_mechanism' })
  const gear = 'create:incomplete_precision_mechanism'
  const deploy = part => ({
    type: 'create:deploying',
    ingredients: [{ item: gear }, part],
    results: [{ id: gear }]
  })
  event.custom({
    type: 'create:sequenced_assembly',
    ingredient: { tag: 'c:plates/gold' },
    transitional_item: { id: gear },
    loops: 5,
    sequence: [
      deploy({ item: 'create:cogwheel' }),
      deploy({ item: 'create:large_cogwheel' }),
      deploy({ tag: 'c:nuggets/iron' }),
      {
        type: 'create:filling',
        ingredients: [{ item: gear }, fluidId('alcohol_industry:vodka', 50)],
        results: [{ id: gear }]
      }
    ],
    results: [
      { id: 'create:precision_mechanism', chance: 120 },
      { id: 'create:golden_sheet', chance: 8 },
      { id: 'create:andesite_alloy', chance: 8 },
      { id: 'create:cogwheel', chance: 5 },
      { id: 'minecraft:gold_nugget', chance: 3 },
      { id: 'create:shaft', chance: 2 },
      { id: 'create:crushed_raw_gold', chance: 2 },
      { id: 'minecraft:iron_ingot' },
      { id: 'minecraft:clock' }
    ]
  }).id('kubejs:alcohol/precision_mechanism')

  // 2. Прочный лист: после лавы пропитка ромом
  event.remove({ id: 'create:sequenced_assembly/sturdy_sheet' })
  const sheet = 'create:unprocessed_obsidian_sheet'
  const fill = f => ({ type: 'create:filling', ingredients: [{ item: sheet }, f], results: [{ id: sheet }] })
  const press = { type: 'create:pressing', ingredients: [{ item: sheet }], results: [{ id: sheet }] }
  event.custom({
    type: 'create:sequenced_assembly',
    ingredient: { tag: 'c:dusts/obsidian' },
    transitional_item: { id: sheet },
    loops: 1,
    sequence: [
      fill(fluidId('minecraft:lava', 500)),
      fill(fluidId('alcohol_industry:rum', 100)),
      press,
      press
    ],
    results: [{ id: 'create:sturdy_sheet' }]
  }).id('kubejs:alcohol/sturdy_sheet')

  // 3. Перегонка в этанол Immersive Engineering (миксер с нагревом)
  const distill = (name, input, out, fusel) => event.custom({
    type: 'create:mixing',
    heat_requirement: 'heated',
    ingredients: [input],
    results: [{ id: 'immersiveengineering:ethanol', amount: out }]
      .concat(fusel ? [{ id: 'kubejs:fusel_oil', amount: fusel }] : [])
  }).id(`kubejs:alcohol/ethanol_from_${name}`)

  distill('strong', fluid('kubejs:strong_alcohol', 1000), 500, 50)
  distill('weak', fluid('kubejs:weak_alcohol', 1000), 200)
  distill('wine', { tag: 'create_winery:alcoholic_beverages' }, 100)

  // 4. Крепкий алкоголь как топливо горелки всполоха (через солому)
  event.custom({
    type: 'createaddition:liquid_burning',
    ingredients: [fluid('kubejs:strong_alcohol', 1000)],
    results: [],
    burn_time: 8000
  }).id('kubejs:alcohol/burn_strong')
})
