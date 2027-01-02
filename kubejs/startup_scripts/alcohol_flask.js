// Настойки на металлах и Всефляга
StartupEvents.registry('fluid', event => {
  const tinctures = { atm_tincture: 0xd9a514, vibranium_tincture: 0x26c9a8, unobtainium_tincture: 0xd152e3 }
  Object.entries(tinctures).forEach(([name, color]) => event.create(name, 'thin').tint(color).noBlock())
})

StartupEvents.registry('mob_effect', event => {
  event.create('master_booze')
    .beneficial()
    .color(0xd152e3)
    .modifyAttribute('minecraft:player.block_interaction_range', 'kubejs:master_booze_block_reach', 2, 'add_value')
    .modifyAttribute('minecraft:player.entity_interaction_range', 'kubejs:master_booze_entity_reach', 1, 'add_value')
})

StartupEvents.registry('item', event => {
  const bottles = { atm_tincture: 0xd9a514, vibranium_tincture: 0x26c9a8, unobtainium_tincture: 0xd152e3 }
  Object.entries(bottles).forEach(([name, color]) => {
    event.create(`${name}_bottle`).texture('minecraft:item/honey_bottle').color(color).maxStackSize(16)
  })

  const TIME = 12000 // 10 минут: и эффекты, и перезарядка
  event.create('all_booze_flask')
    .texture('mekanism:item/canteen')
    .unstackable()
    .rarity('epic')
    .glow(true)
    .useAnimation('drink')
    .useDuration((stack, entity) => 32)
    .use((level, player, hand) => true)
    .finishUsing((stack, level, entity) => {
      if (!level.isClientSide() && entity.isPlayer()) {
        const effects = entity.potionEffects
        effects.add('minecraft:haste', TIME, 1)
        effects.add('minecraft:resistance', TIME, 0)
        effects.add('minecraft:health_boost', TIME, 1)
        effects.add('minecraft:luck', TIME, 0)
        effects.add('kubejs:master_booze', TIME, 0)
        entity.addItemCooldown(stack.item, TIME)
        // считается за три напитка (server_scripts/alcohol/drunk.js)
        entity.persistentData.putDouble('alc_level', entity.persistentData.getDouble('alc_level') + 3)
      }
      return stack // фляга не кончается
    })
})
