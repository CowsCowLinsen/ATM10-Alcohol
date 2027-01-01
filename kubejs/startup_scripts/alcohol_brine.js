// Рассол: снимает опьянение и похмелье
StartupEvents.registry('item', event => {
  event.create('brine')
    .texture('minecraft:item/honey_bottle')
    .color(0x9bbf5a)
    .maxStackSize(16)
    .useAnimation('drink')
    .useDuration((stack, entity) => 32)
    .use((level, player, hand) => true)
    .finishUsing((stack, level, entity) => {
      if (!level.isClientSide() && entity.isPlayer()) {
        entity.persistentData.putDouble('alc_level', 0)
        entity.persistentData.putBoolean('alc_blackout', false)
        entity.persistentData.putInt('alc_stage', 0)
        ;['nausea', 'slowness', 'weakness', 'darkness', 'blindness', 'mining_fatigue', 'hunger']
          .forEach(name => entity.removeEffect(`minecraft:${name}`))
      }
      stack.shrink(1)
      return stack
    })
})
