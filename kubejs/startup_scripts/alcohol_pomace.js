// Граппа из виноградного жмыха
StartupEvents.registry('fluid', event => {
  event.create('grappa', 'thin').tint(0xe8dfb0).noBlock()
})

StartupEvents.registry('item', event => {
  event.create('grappa_bottle')
    .texture('minecraft:item/honey_bottle')
    .color(0xe8dfb0)
    .maxStackSize(16)
    .useAnimation('drink')
    .useDuration((stack, entity) => 32)
    .use((level, player, hand) => true)
    .finishUsing((stack, level, entity) => {
      if (!level.isClientSide() && entity.isPlayer()) {
        entity.potionEffects.add('minecraft:strength', 1200, 0)
        // считается за один напиток (server_scripts/alcohol/drunk.js)
        entity.persistentData.putDouble('alc_level', entity.persistentData.getDouble('alc_level') + 1)
      }
      stack.shrink(1)
      return stack
    })
})
