const ALCOHOL_NAMES = {
  fluids: {
    stillage: ['Барда', 'Stillage'],
    fusel_oil: ['Сивушное масло', 'Fusel Oil'],
    rectified_spirit: ['Спирт-ректификат', 'Rectified Spirit'],
    pure_spirit: ['Чистый спирт', 'Pure Spirit'],
    atm_tincture: ['Настойка на всемодии', 'Allthemodium Tincture'],
    vibranium_tincture: ['Настойка на вибрании', 'Vibranium Tincture'],
    unobtainium_tincture: ['Настойка на анобтании', 'Unobtainium Tincture']
  },
  items: {
    machine_grease: ['Машинная смазка', 'Machine Grease'],
    synthetic_rubber: ['Синтетический каучук', 'Synthetic Rubber'],
    pure_silicon: ['Чистый кремний', 'Pure Silicon'],
    all_booze_flask: ['Всефляга', 'Allthebooze Flask'],
    brine: ['Рассол', 'Pickle Brine']
  }
}

;['ru_ru', 'en_us'].forEach((lang, i) => {
  ClientEvents.lang(lang, event => {
    Object.entries(ALCOHOL_NAMES.fluids).forEach(([id, names]) => {
      event.add(`fluid_type.kubejs.${id}`, names[i])
      event.add(`fluid.kubejs.${id}`, names[i])
      event.add(`item.kubejs.${id}_bucket`, i === 0 ? `Ведро: ${names[i]}` : `${names[i]} Bucket`)
    })
    event.add('effect.kubejs.master_booze', i === 0 ? 'Всенапиток' : 'Allthebooze')
    const messages = {
      alc_stage1: ['Вы навеселе', 'You feel tipsy'],
      alc_stage2: ['Вы пьяны', 'You are drunk'],
      alc_stage3: ['Вы перебрали. Пора остановиться', 'You had too much. Time to stop'],
      alc_stage4: ['Отключка...', 'Blackout...'],
      alc_hangover: ['Похмелье. Поможет рассол', 'Hangover. Brine helps']
    }
    Object.entries(messages).forEach(([key, text]) => event.add(`message.kubejs.${key}`, text[i]))
    Object.entries(ALCOHOL_NAMES.items).forEach(([id, names]) => event.add(`item.kubejs.${id}`, names[i]))
  })
})
