// Слив бутылок обратно в жидкость (Item Drain). Розлив уже есть в модах и в наших рецептах
ServerEvents.recipes(event => {
  const drain = (item, fluid) => event.custom({
    type: 'create:emptying',
    ingredients: [{ item: item }],
    results: [{ id: 'minecraft:glass_bottle' }, { id: fluid, amount: 250 }]
  }).id(`kubejs:alcohol/drain/${item.split(':')[1]}`)

  ;['vodka', 'whiskey', 'rum', 'tequila', 'beer', 'cider', 'apple_wine']
    .forEach(n => drain(`alcohol_industry:${n}`, `alcohol_industry:${n}`))
  drain('alcohol_industry:alcohol_base', 'alcohol_industry:alcohol_base_fluid')
  ;['grappa', 'atm_tincture', 'vibranium_tincture', 'unobtainium_tincture']
    .forEach(n => drain(`kubejs:${n}_bottle`, `kubejs:${n}`))
})
