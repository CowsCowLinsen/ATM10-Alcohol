// Отходы и спирт: новые жидкости и предметы
StartupEvents.registry('fluid', event => {
  const fluids = { stillage: 0x8a6a3b, fusel_oil: 0xb8a12e, rectified_spirit: 0xd8e4ea, pure_spirit: 0xbfefff }
  Object.entries(fluids).forEach(([name, color]) => event.create(name, 'thin').tint(color).noBlock())
})

StartupEvents.registry('item', event => {
  event.create('machine_grease').texture('minecraft:item/slime_ball').color(0xb8a12e)
  event.create('synthetic_rubber').texture('minecraft:item/dried_kelp').color(0x555555)
  event.create('pure_silicon').texture('ae2:item/silicon').color(0xbfefff)
})
