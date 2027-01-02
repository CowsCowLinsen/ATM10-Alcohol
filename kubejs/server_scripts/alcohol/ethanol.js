// Единый этанол: всё производство выдаёт этанол Immersive Engineering, все машины берут c:ethanol

ServerEvents.tags('fluid', event => {
  event.add('c:ethanol', 'mekanismgenerators:bioethanol')
  ;['immersiveengineering:ethanol', 'modern_industrialization:ethanol', 'pneumaticcraft:ethanol']
    .forEach(id => event.add('c:bioethanol', id))
})

const UNIFIED_ETHANOL = {
  "modern_industrialization:oil/distillation/ethanol_from_sugar": {"type":"modern_industrialization:distillery","duration":800,"eu":8,"fluid_inputs":[{"amount":1000,"fluid":"modern_industrialization:sugar_solution"}],"fluid_outputs":[{"amount":10,"fluid":"immersiveengineering:ethanol"}]},
  "modern_industrialization:oil/chemical_reactor/raw_biodiesel_to_biodiesel": {"type":"modern_industrialization:chemical_reactor","eu":16,"duration":200,"fluid_inputs":[{"fluid":"modern_industrialization:raw_biodiesel","amount":1000},{"fluid":"modern_industrialization:steam","amount":1000}],"fluid_outputs":[{"fluid":"modern_industrialization:biodiesel","amount":700},{"fluid":"immersiveengineering:ethanol","amount":250}]},
  "modern_industrialization:oil/chemical_reactor/ethylene_to_ethanol": {"type":"modern_industrialization:chemical_reactor","eu":10,"duration":140,"fluid_inputs":[{"fluid":"modern_industrialization:ethylene","amount":200},{"fluid":"minecraft:water","amount":200},{"fluid":"modern_industrialization:sulfuric_acid","amount":35}],"fluid_outputs":[{"fluid":"immersiveengineering:ethanol","amount":200}]},
  "modern_industrialization:oil/chemical_reactor/ethanol_to_diethyl_ether": {"type":"modern_industrialization:chemical_reactor","eu":20,"duration":300,"fluid_inputs":[{"amount":500,"tag":"c:ethanol"},{"fluid":"modern_industrialization:acrylic_acid","amount":25}],"fluid_outputs":[{"fluid":"modern_industrialization:diethyl_ether","amount":250},{"fluid":"minecraft:water","amount":250}]},
  "modern_industrialization:oil/chemical_reactor/ethanol_to_ethylene": {"type":"modern_industrialization:chemical_reactor","eu":10,"duration":280,"fluid_inputs":[{"amount":1000,"tag":"c:ethanol"}],"item_inputs":[{"tag":"c:dusts/sulfur","amount":1}],"fluid_outputs":[{"fluid":"modern_industrialization:ethylene","amount":500},{"fluid":"modern_industrialization:sulfuric_acid","amount":400}]},
  "modern_industrialization:oil/chemical_reactor/plant_oil_to_raw_biodiesel": {"type":"modern_industrialization:chemical_reactor","eu":12,"duration":300,"fluid_inputs":[{"fluid":"modern_industrialization:plant_oil","amount":6000},{"amount":400,"tag":"c:ethanol"},{"fluid":"modern_industrialization:sodium_hydroxide","amount":100}],"fluid_outputs":[{"fluid":"modern_industrialization:raw_biodiesel","amount":1500}]},
  "modern_industrialization:oil/chemical_reactor/ethanol_to_butadiene": {"type":"modern_industrialization:chemical_reactor","eu":16,"duration":300,"fluid_inputs":{"amount":750,"tag":"c:ethanol"},"item_inputs":{"tag":"c:tiny_dusts/aluminum","amount":1},"fluid_outputs":[{"fluid":"modern_industrialization:butadiene","amount":375},{"fluid":"minecraft:water","amount":750},{"fluid":"modern_industrialization:hydrogen","amount":250}]},
  "pneumaticcraft:thermo_plant/ethanol_from_potato": {"type":"pneumaticcraft:thermo_plant","exothermic":true,"inputs":{"fluid":{"amount":100,"tag":"pneumaticcraft:yeast_culture"},"item":{"tag":"c:crops/potato"}},"outputs":{"fluid_output":{"amount":25,"id":"immersiveengineering:ethanol"}},"speed":0.25,"temperature":{"max":333,"min":303}},
  "pneumaticcraft:thermo_plant/ethanol_from_poisonous_potato": {"type":"pneumaticcraft:thermo_plant","exothermic":true,"inputs":{"fluid":{"amount":100,"tag":"pneumaticcraft:yeast_culture"},"item":{"item":"minecraft:poisonous_potato"}},"outputs":{"fluid_output":{"amount":50,"id":"immersiveengineering:ethanol"}},"speed":0.25,"temperature":{"max":333,"min":303}},
  "pneumaticcraft:thermo_plant/ethanol_from_sweet_berries": {"type":"pneumaticcraft:thermo_plant","exothermic":true,"inputs":{"fluid":{"amount":100,"tag":"pneumaticcraft:yeast_culture"},"item":{"item":"minecraft:sweet_berries"}},"outputs":{"fluid_output":{"amount":20,"id":"immersiveengineering:ethanol"}},"speed":0.4,"temperature":{"max":333,"min":303}},
  "pneumaticcraft:thermo_plant/ethanol_from_apple": {"type":"pneumaticcraft:thermo_plant","exothermic":true,"inputs":{"fluid":{"amount":100,"tag":"pneumaticcraft:yeast_culture"},"item":{"item":"minecraft:apple"}},"outputs":{"fluid_output":{"amount":50,"id":"immersiveengineering:ethanol"}},"speed":0.25,"temperature":{"max":333,"min":303}},
  "pneumaticcraft:thermo_plant/ethanol_from_sugar": {"type":"pneumaticcraft:thermo_plant","exothermic":true,"inputs":{"fluid":{"amount":100,"tag":"pneumaticcraft:yeast_culture"},"item":{"item":"minecraft:sugar"}},"outputs":{"fluid_output":{"amount":50,"id":"immersiveengineering:ethanol"}},"speed":0.5,"temperature":{"max":333,"min":303}},
  "pneumaticcraft:thermo_plant/ethanol_from_melon": {"type":"pneumaticcraft:thermo_plant","exothermic":true,"inputs":{"fluid":{"amount":100,"tag":"pneumaticcraft:yeast_culture"},"item":{"item":"minecraft:melon_slice"}},"outputs":{"fluid_output":{"amount":10,"id":"immersiveengineering:ethanol"}},"speed":0.4,"temperature":{"max":333,"min":303}},
}

ServerEvents.recipes(event => {
  Object.entries(UNIFIED_ETHANOL).forEach(([id, recipe]) => {
    event.remove({ id: id })
    event.custom(recipe).id(`kubejs:ethanol/${id.replace(':', '/')}`)
  })
})
