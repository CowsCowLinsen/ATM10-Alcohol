// Опьянение: напиток +1, Всефляга +3, минус 1 каждые 2 минуты
const ALC_DECAY = 40 / 2400
const ALC_DRINKS = ['vodka', 'whiskey', 'rum', 'tequila', 'beer', 'cider', 'apple_wine']
  .map(n => `alcohol_industry:${n}`)
  .concat(['merlot', 'cabernet_sauvignon', 'pinot_noir', 'bordeaux', 'zinfandel', 'chardonnay', 'riesling', 'champaign', 'rose', 'cider']
    .map(n => `create_winery:${n}`))

function alcUpdate(player) {
  const data = player.persistentData
  const drinks = Math.ceil(data.getDouble('alc_level') - 0.001)
  const stage = drinks >= 8 ? 4 : drinks >= 6 ? 3 : drinks >= 4 ? 2 : drinks >= 1 ? 1 : 0
  const add = (name, time, power) => player.potionEffects.add(`minecraft:${name}`, time, power)

  if (stage >= 2) {
    add('nausea', 200, 0)
    add('slowness', 100, stage === 4 ? 3 : 0)
  }
  if (stage >= 3) {
    add('weakness', 100, 0)
    add('darkness', 100, 0)
  }
  if (stage === 4) {
    add('blindness', 100, 0)
    data.putBoolean('alc_blackout', true)
  }
  // Похмелье после отключки, когда опьянение спало
  if (stage < 2 && data.getBoolean('alc_blackout')) {
    data.putBoolean('alc_blackout', false)
    add('mining_fatigue', 6000, 0)
    add('hunger', 6000, 0)
    player.setStatusMessage(Text.translate('message.kubejs.alc_hangover'))
  }
  if (stage > data.getInt('alc_stage')) {
    player.setStatusMessage(Text.translate(`message.kubejs.alc_stage${stage}`))
  }
  data.putInt('alc_stage', stage)
}

ALC_DRINKS.forEach(id => ItemEvents.foodEaten(id, event => {
  const player = event.player
  if (!player) return
  player.persistentData.putDouble('alc_level', player.persistentData.getDouble('alc_level') + 1)
  alcUpdate(player)
}))

PlayerEvents.tick(event => {
  const player = event.player
  if (player.level.isClientSide() || player.tickCount % 40 !== 0) return
  const level = player.persistentData.getDouble('alc_level')
  if (level <= 0 && !player.persistentData.getBoolean('alc_blackout')) return
  player.persistentData.putDouble('alc_level', Math.max(0, level - ALC_DECAY))
  alcUpdate(player)
})

PlayerEvents.respawned(event => {
  const data = event.player.persistentData
  data.remove('alc_level')
  data.remove('alc_blackout')
  data.remove('alc_stage')
})

ServerEvents.recipes(event => {
  event.custom({
    type: 'create:mixing',
    ingredients: [
      { type: 'neoforge:single', fluid: 'kubejs:stillage', amount: 250 },
      { item: 'minecraft:carrot' },
      { item: 'minecraft:beetroot' }
    ],
    results: [{ id: 'kubejs:brine', count: 2 }]
  }).id('kubejs:alcohol/brine')
})
