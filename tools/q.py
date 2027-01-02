import hashlib,json,re,glob,os,collections
REPO='/home/claude/atm/config/ftbquests/quests'; OUT='/home/claude/out/config/ftbquests/quests'
def hid(k): return '%016X'%(int(hashlib.sha1(('alc:'+k).encode()).hexdigest()[:16],16)&0x7FFFFFFFFFFFFFFF)
ai=lambda x:'alcohol_industry:'+x; cw=lambda x:'create_winery:'+x
def flt(expr): return ('F',expr)
def anyof(*ids): return flt('or('+''.join(f'item({i})' for i in ids)+')')
Q=[]
def q(key,x,y,task,deps,ru,en,rew=(),xp=20,size=1.25,shape=None,icon=None):
    Q.append(dict(key=key,x=x,y=y,task=task,deps=deps,ru=ru,en=en,rew=rew,xp=xp,size=size,shape=shape,icon=icon))

q('start',0,0,None,[],
 ('&6Добро пожаловать в винокурню&r','Два мода, один принцип: &aсначала налей, потом собирай&r.',['&6Alcohol Industry&r варит напитки как жидкости: их гоняют по трубам и тратят в производстве.','&5Winery&r выращивает виноград и даёт вино в бутылках.','','Без &bводки&r не собрать &6точный механизм&r, без &6рома&r не получить &7прочный лист&r.']),
 ('&6Welcome to the Distillery&r','Two mods, one rule: &apour first, build second&r.',['&6Alcohol Industry&r makes drinks as fluids you can pipe into production.','&5Winery&r grows grapes and bottles wine.','','No &bVodka&r, no &6Precision Mechanism&r. No &6Rum&r, no &7Sturdy Sheet&r.']),
 rew=[('minecraft:glass',16),('minecraft:sugar',16)],size=2.5,shape='gear',icon=ai('vodka'))

# Alcohol Industry
q('tube',2,-2,ai('glass_tube'),['start'],
 ('&bСтеклянная трубка&r','Основа перегонного котла.',['&e6 стекла&r двумя столбиками дают &e2 трубки&r. Для котла нужны обе.']),
 ('&bGlass Tube&r','The heart of the boiler.',['&e6 glass&r in two columns make &e2 tubes&r. The boiler needs both.']))
q('ctrl',2,-4,ai('temperature_controller'),['start'],
 ('&cРегулятор температуры&r','Чтобы варить, а не жечь.',['Порошок всполоха в центре, вокруг медь и редстоун.','Для котла понадобится &e3 штуки&r.']),
 ('&cTemperature Controller&r','Brew, don\'t burn.',['Blaze powder in the middle, copper and redstone around it.','The boiler needs &e3&r.']))
q('boiler',4,-3,ai('alcohol_boiler'),['tube','ctrl'],
 ('&6Перегонный котёл&r','Здесь база становится напитком.',['Ставится &cнад горящей горелкой всполоха&r, нужен обычный нагрев.','Жидкость заливается в входной бак, добавки кладутся внутрь. Готовое откачивайте трубой.','','Очки инженера показывают баки и нагрев.']),
 ('&6Alcohol Boiler&r','Turns the base into a drink.',['Place it &cabove a lit Blaze Burner&r. Regular heat is enough.','Pipe the base into its input tank, put the ingredients inside and pipe the result out.','','Engineer\'s Goggles show tanks and heat.']),
 rew=[('create:fluid_pipe',8),('create:mechanical_pump',1)],size=1.75,shape='gear')
q('base',6,-3,ai('alcohol_base_bucket'),['boiler'],
 ('&eАлкогольная база&r','Заготовка для крепких напитков и пива.',['&6Миксер с нагревом&r: 1000 mB воды, 5 сахара, 2 сладкие ягоды, 1 коричневый гриб.','Выходит &e750 mB&r базы и &e250 mB барды&r. Котлу нужно &e1000 mB&r базы. Барду откачивайте, иначе миксер встанет.']),
 ('&eAlcohol Base&r','The starting point for beer and spirits.',['&6Heated Mixer&r: 1000 mB water, 5 sugar, 2 sweet berries, 1 brown mushroom.','You get &e750 mB&r of base and &e250 mB of stillage&r. The boiler needs &e1000 mB&r. Pump the stillage out or the mixer stops.']),
 rew=[('minecraft:sweet_berries',16),('minecraft:sugar',32)])

drinks=[('vodka',-6,'&bВодка&r','Картофель и сахар.','potato and sugar','&bVodka&r','Нужна для точных механизмов.','Needed for Precision Mechanisms.',[('minecraft:potato',16)]),
 ('whiskey',-4.5,'&6Виски&r','Пшеничная мука и сахар.','wheat flour and sugar','&6Whiskey&r','Крепкий: годится в топливо и на этанол.','Strong: fuel and ethanol.',[('minecraft:wheat',16)]),
 ('rum',-3,'&6Ром&r','Сахарный тростник.','sugar cane','&6Rum&r','Нужен для прочных листов.','Needed for Sturdy Sheets.',[('minecraft:sugar_cane',16)]),
 ('tequila',-1.5,'&aТекила&r','Сахарный тростник и сахар.','sugar cane and sugar','&aTequila&r','Крепкая: годится в топливо и на этанол.','Strong: fuel and ethanol.',[('minecraft:sugar_cane',16)]),
 ('beer',0,'&eПиво&r','Пшеничная мука и семена пшеницы.','wheat flour and wheat seeds','&eBeer&r','Слабое: идёт только на этанол.','Weak: ethanol only.',[('minecraft:bread',8)])]
for n,y,rt,ring,eing,et,ruse,euse,rw in drinks:
    q(n,8.5,y,ai(n),['base'],
      (rt,ruse,[f'Котёл: &e1000 mB базы&r + {ring[0].lower()+ring[1:-1]}.','Разлейте носиком в стеклянные бутылки, по &e250 mB&r.']),
      (et,euse,[f'Boiler: &e1000 mB base&r + {eing}.','Bottle it with a Spout, &e250 mB&r per glass bottle.']),rew=rw)

q('press',2,2,ai('juice_press'),['start'],
 ('&aСоковыжималка&r','Яблоко в 250 mB сока.',['Нужны &6механический пресс&r, бак и доски.','Вращение ей не требуется: положите яблоки и откачивайте сок.']),
 ('&aJuice Press&r','One apple, 250 mB of juice.',['Crafted from a &6Mechanical Press&r, a tank and planks.','It needs no rotation: insert apples and pipe the juice out.']),rew=[('minecraft:apple',16)])
q('barrel',4,2,ai('fermentation_barrel'),['press'],
 ('&6Бродильная бочка&r','Время делает своё дело.',['Вмещает &e4000 mB&r, начинает бродить от &e100 mB&r.','Сок за &e2 минуты&r становится забродившим, ещё за &e5 минут&r яблочным вином.']),
 ('&6Fermentation Barrel&r','Let time do the work.',['Holds &e4000 mB&r, needs at least &e100 mB&r.','Juice ferments in &e2 minutes&r, then turns into apple wine in &e5 more&r.']),size=1.75,shape='gear')
q('ferm',6,2,ai('fermented_apple_juice_bucket'),['barrel'],
 ('&6Забродивший сок&r','Развилка: сидр или вино.',['Откачайте вовремя, иначе он дозреет в вино.']),
 ('&6Fermented Apple Juice&r','Cider or wine? Decide now.',['Pipe it out in time or it matures into wine.']))
q('awine',8.5,1.5,ai('apple_wine'),['ferm'],
 ('&cЯблочное вино&r','Просто подождите.',['Оставьте сок в бочке, затем разлейте по бутылкам.']),
 ('&cApple Wine&r','Just wait.',['Leave the juice in the barrel, then bottle it.']))
q('cider',8.5,3,ai('cider'),['ferm','boiler'],
 ('&eСидр&r','Второй заход через котёл.',['Котёл: &e1000 mB забродившего сока&r + яблоко.']),
 ('&eCider&r','A second pass through the boiler.',['Boiler: &e1000 mB fermented juice&r + an apple.']))

# Winery
q('grapes',0,5,anyof(cw('red_grapes'),cw('white_grapes')),['start'],
 ('&5Виноград&r','Ищите на равнинах и в лесах.',['Спелый куст собирается &eправой кнопкой&r.']),
 ('&5Grapes&r','Look in plains and forests.',['&eRight-click&r a mature bush to harvest it.']),rew=[('minecraft:bone_meal',16)],icon=cw('red_grapes'))
q('pomace',2,5,flt('item_tag(create_winery:grape_pomaces)'),['grapes'],
 ('&5Виноградный жмых&r','Сырьё для погреба.',['&6Пресс над чашей&r: 3 грозди дают 1 жмых.','Вручную в верстаке выходит дороже: нужно 5 гроздей.']),
 ('&5Grape Pomace&r','Raw material for the cellar.',['&6Press over a Basin&r: 3 grapes make 1 pomace.','Hand crafting costs more: 5 grapes.']),icon=cw('red_grape_pomace'))
q('cellar',4,5,cw('wine_cellar'),['pomace'],
 ('&6Винный погреб&r','Жмых внутрь, бутылка наружу.',['Выдержка занимает &e30 секунд&r.','Сорт выпадает &dслучайно&r внутри цвета. Подачу можно автоматизировать воронками.']),
 ('&6Wine Cellar&r','Pomace in, bottle out.',['Maturing takes &e30 seconds&r.','The variety is &drandom&r within its colour. Hoppers can feed it.']),size=1.75,shape='gear')
q('red',6,4,flt('item_tag(create_winery:red_wines)'),['cellar'],
 ('&4Красное вино&r','Любой красный сорт.',['Из &4красного&r жмыха.']),('&4Red Wine&r','Any red variety.',['Made from &4red&r pomace.']),icon=cw('merlot'))
q('white',6,6,flt('item_tag(create_winery:white_wines)'),['cellar'],
 ('&fБелое вино&r','Любой белый сорт.',['Из &fбелого&r жмыха.']),('&fWhite Wine&r','Any white variety.',['Made from &fwhite&r pomace.']),icon=cw('chardonnay'))
q('rose',8.5,5,cw('rose'),['red','white'],
 ('&dРозе&r','Смесь двух цветов.',['Положите в погреб &4красный&r и &fбелый&r жмых вместе.']),('&dRosé&r','A blend of both.',['Put &4red&r and &fwhite&r pomace into the cellar together.']),xp=50)

# Production
q('mech',12,-6,'create:precision_mechanism',['vodka'],
 ('&6Точный механизм&r','Шестерни промываются водкой.',['В сборочной линии добавился &bносик с водкой&r.','Порядок: шестерня, большая шестерня, железный самородок, &e50 mB водки&r. &e5 кругов&r, всего &e250 mB&r.']),
 ('&6Precision Mechanism&r','Gears get a vodka rinse.',['The line now has a &bVodka Spout&r.','Order: cogwheel, large cogwheel, iron nugget, &e50 mB vodka&r. &e5 loops&r, &e250 mB&r total.']),xp=100,size=2.0,shape='gear')
q('sheet',12,-3,'create:sturdy_sheet',['rum'],
 ('&7Прочный лист&r','Пропитка ромом.',['Обсидиановая пыль: &6500 mB лавы&r, затем &e100 mB рома&r, затем два пресса.']),
 ('&7Sturdy Sheet&r','Tempered with rum.',['Obsidian dust: &6500 mB lava&r, then &e100 mB rum&r, then two presses.']),xp=100,size=2.0,shape='gear')
q('ethanol',12,0,'immersiveengineering:ethanol_bucket',['boiler','base'],
 ('&aЭтанол&r','Алкоголь уходит в энергетику.',['&6Миксер с нагревом&r перегоняет напитки в этанол Immersive Engineering:','1000 mB крепкого = &e500 mB&r и 50 mB сивушного масла','1000 mB пива, сидра или яблочного вина = &e200 mB&r','1 бутылка вина Winery = &e100 mB&r']),
 ('&aEthanol&r','Booze becomes energy.',['A &6heated Mixer&r turns drinks into Immersive Engineering ethanol:','1000 mB spirit = &e500 mB&r and 50 mB fusel oil','1000 mB beer, cider or apple wine = &e200 mB&r','1 bottle of Winery wine = &e100 mB&r']),xp=75,size=1.5)
q('straw',12,2.5,'createaddition:straw',['ethanol'],
 ('&cПьяный всполох&r','Горелке тоже наливают.',['Примените &eсоломинку&r на горелке всполоха и подайте трубой водку, виски, ром или текилу.']),
 ('&cTipsy Blaze&r','The burner drinks too.',['Use a &eStraw&r on a Blaze Burner, then pipe in vodka, whiskey, rum or tequila.']),xp=75)
q('master',15,-3,None,['mech','sheet','straw','rose','awine','cider','whiskey','tequila','beer'],
 ('&d&lМастер-винокур&r','Цех работает, погреб полон.',['Отметьте квест и заберите награду.']),
 ('&d&lMaster Distiller&r','The line runs, the cellar is full.',['Check it off and claim your reward.']),
 rew=[('create:brass_ingot',32),('minecraft:golden_apple',4)],xp=500,size=3.0,shape='gear',icon=ai('whiskey'))

# --- отходы, спирт, Всефляга ---
def n(key,x,y,task,deps,ru,en,**kw): q(key,x,y,task,deps,ru,en,**kw)
def T(rt,rs,rd,et,es,ed): return (rt,rs,rd),(et,es,ed)
def add(key,x,y,task,deps,texts,**kw): q(key,x,y,task,deps,texts[0],texts[1],**kw)
add('stillage',2,9,'kubejs:stillage_bucket',['base'],T('&6Барда&r','Отход, который не пропадёт.',['Остаётся с каждой партии базы: &e250 mB&r.','500 mB в миксере дают &e3 костной муки&r.'],'&6Stillage&r','Waste not.',['Every batch of base leaves &e250 mB&r.','500 mB in a Mixer make &e3 bone meal&r.']))
add('biofuel',4,9,'mekanism:bio_fuel',['stillage'],T('&aБиотопливо&r','Барда в топливо.',['&6Миксер с нагревом&r: 500 mB барды и семена пшеницы.'],'&aBio Fuel&r','Stillage to fuel.',['&6Heated Mixer&r: 500 mB stillage and wheat seeds.']))
add('fusel',2,12,'kubejs:fusel_oil_bucket',['ethanol'],T('&eСивушное масло&r','Побочный продукт перегонки.',['Получается при перегонке крепкого алкоголя в этанол и при производстве ректификата.','Разделяйте жидкости &6умными трубами&r с фильтром.'],'&eFusel Oil&r','A by-product of distilling.',['Comes from distilling spirits into ethanol and from rectification.','Separate fluids with filtered &6Smart Pipes&r.']),size=1.75)
add('grease',4,11,'kubejs:machine_grease',['fusel'],T('&6Машинная смазка&r','Чтобы крутилось.',['Миксер: &e250 mB масла&r и шарик слизи.'],'&6Machine Grease&r','Keeps things spinning.',['Mixer: &e250 mB fusel oil&r and a slimeball.']))
add('bearing',6,11,'aeronautics:propeller_bearing',['grease'],T('&bПодшипник пропеллера&r','Без смазки не взлететь.',['Теперь в рецепте &eдве порции смазки&r по бокам.'],'&bPropeller Bearing&r','No grease, no flight.',['The recipe now needs &etwo Machine Grease&r.']),xp=75)
add('rubber',4,12.5,'kubejs:synthetic_rubber',['fusel'],T('&8Каучук&r','Дешёвые ремни.',['&6Миксер с нагревом&r: 250 mB масла и 2 сушёные ламинарии.','3 каучука дают &e4 ремня&r.'],'&8Synthetic Rubber&r','Cheap belts.',['&6Heated Mixer&r: 250 mB oil and 2 dried kelp.','3 rubber make &e4 belts&r.']))
add('resin',4,14,'immersiveengineering:phenolic_resin_bucket',['fusel'],T('&6Фенольная смола&r','Путь к пластику.',['&6Миксер с нагревом&r: 500 mB масла в 250 mB смолы. Из смолы делают дюропласт.'],'&6Phenolic Resin&r','On the way to plastic.',['&6Heated Mixer&r: 500 mB oil into 250 mB resin, used for Duroplast.']))
add('lacquer',6,13,'aeronautics:white_envelope',['fusel'],T('&fЛакированная оболочка&r','Шерсть идёт вдвое дальше.',['Залейте &e50 mB масла&r носиком на белую шерсть: выйдет &e4 оболочки&r.'],'&fLacquered Envelope&r','Twice the yield.',['Spout &e50 mB fusel oil&r onto white wool for &e4 envelopes&r.']))
add('rectified',8.5,9,'kubejs:rectified_spirit_bucket',['ethanol'],T('&fРектификат&r','Первая перегонка.',['&6Миксер с нагревом&r: 1000 mB крепкого алкоголя и древесный уголь.','Поставьте фильтр на чашу, иначе без угля пойдёт этанол.'],'&fRectified Spirit&r','First pass.',['&6Heated Mixer&r: 1000 mB spirit and charcoal.','Set a Basin filter, or without charcoal it makes ethanol.']))
add('pure',10.5,9,'kubejs:pure_spirit_bucket',['rectified'],T('&bЧистый спирт&r','Вторая перегонка.',['&cПерегретый&r миксер: 500 mB ректификата дают &e250 mB&r чистого спирта.'],'&bPure Spirit&r','Second pass.',['&cSuperheated&r Mixer: 500 mB rectified spirit make &e250 mB&r.']),xp=100,size=2.0,shape='gear')
add('silicon',12.5,8,'kubejs:pure_silicon',['pure'],T('&bЧистый кремний&r','Чистота решает.',['Миксер: &e8 кремния&r и 100 mB чистого спирта.'],'&bPure Silicon&r','Purity matters.',['Mixer: &e8 silicon&r and 100 mB pure spirit.']))
add('printed',14.5,8,'ae2:printed_silicon',['silicon'],T('&bКремниевая плата&r','Только из чистого кремния.',['Высекатель AE2 с кремниевым или универсальным прессом.'],'&bPrinted Silicon&r','Pure silicon only.',['AE2 Inscriber with a Silicon or Universal Press.']),xp=75)
add('ethene',12.5,10,None,['pure'],T('&aЭтен из спирта&r','Химия для Mekanism.',['&6Миксер с нагревом&r: 250 mB чистого спирта дают &e500 mB этена&r.','Вращающийся конденсатор превращает жидкость в газ.'],'&aEthene from Spirit&r','Chemistry for Mekanism.',['&6Heated Mixer&r: 250 mB pure spirit make &e500 mB ethene&r.','A Rotary Condensentrator turns it into gas.']),icon='mekanism:hdpe_pellet')
for key,x,dep,metal,rn,en_ in (('atm_tincture',12.5,'pure','allthemodium','всемодии','Allthemodium'),('vibranium_tincture',14.5,'atm_tincture','vibranium','вибрании','Vibranium'),('unobtainium_tincture',16.5,'vibranium_tincture','unobtainium','анобтании','Unobtainium')):
    base_ru={'atm_tincture':'чистого спирта','vibranium_tincture':'настойки на всемодии','unobtainium_tincture':'настойки на вибрании'}[key]
    base_en={'atm_tincture':'pure spirit','vibranium_tincture':'Allthemodium tincture','unobtainium_tincture':'Vibranium tincture'}[key]
    add(key,x,12,f'kubejs:{key}_bottle',[dep],T(f'&dНастойка на {rn}&r','Настаивать на металле.',[f'&cПерегретый&r миксер: 1000 mB {base_ru} и &e4 слитка&r.','Разлейте носиком: &e250 mB&r на бутылку.'],f'&d{en_} Tincture&r','Steeped in metal.',[f'&cSuperheated&r Mixer: 1000 mB {base_en} and &e4 ingots&r.','Bottle it with a Spout, &e250 mB&r each.']),xp=200,size=1.75)
add('allwines',11,5,[cw(w) for w in ('merlot','cabernet_sauvignon','pinot_noir','bordeaux','zinfandel','chardonnay','riesling','champaign','rose','cider')],['rose'],T('&4Полная коллекция&r','Все десять напитков погреба.',['Сорт выпадает случайно, так что погребов лучше несколько.'],'&4Full Collection&r','All ten cellar drinks.',['Varieties are random, so build several cellars.']),xp=200,size=2.0,icon=cw('bordeaux'))
add('flask',19,7,'kubejs:all_booze_flask',['master','unobtainium_tincture','allwines'],T('&d&lВсефляга&r','Один глоток вместо тысячи.',['&6Механические крафтеры&r: все 17 напитков и &e4 бутылки&r настойки на анобтании.','','Не кончается. На &e10 минут&r: Спешка II, Сопротивление, больше здоровья, удача и дальность.','Перезарядка тоже 10 минут.','Считается за три напитка.'],'&d&lAllthebooze Flask&r','One sip instead of a thousand.',['&6Mechanical Crafters&r: all 17 drinks and &e4 bottles&r of Unobtainium tincture.','','Never runs out. For &e10 minutes&r: Haste II, Resistance, extra health, luck and reach.','10 minute cooldown.','Counts as three drinks.']),xp=2000,size=3.5,shape='gear')

add('measure',0,16,None,['start'],T('&cЗнай меру&r','Алкоголь копится.',['Каждый напиток +1, каждые &e2 минуты&r минус 1.','&e1–3&r: навеселе.','&e4–5&r: тошнота и замедление.','&e6–7&r: ещё слабость и темнота.','&e8+&r: отключка, затем похмелье на 5 минут.','Всефляга считается за три.'],'&cKnow Your Limit&r','It adds up.',['Each drink is +1, and &e2 minutes&r take 1 away.','&e1-3&r: tipsy.','&e4-5&r: nausea and slowness.','&e6-7&r: plus weakness and darkness.','&e8+&r: blackout, then a 5 minute hangover.','The Flask counts as three.']),icon=ai('beer'),size=1.75)
add('brine',2,16,'kubejs:brine',['measure','stillage'],T('&aРассол&r','Утро после.',['Миксер: &e250 mB барды&r, морковь и свёкла дают &e2 рассола&r.','Снимает опьянение и похмелье.'],'&aPickle Brine&r','The morning after.',['Mixer: &e250 mB stillage&r, a carrot and a beetroot make &e2&r.','Clears drunkenness and hangover.']),rew=[('minecraft:carrot',16),('minecraft:beetroot',16)])

# --- уроки и юмор ---
def lesson(key,x,dep,rt,rs,rd,et,es,ed):
    q(key,x,-9,None,[dep],(rt,rs,rd),(et,es,ed),shape='square',icon='create:goggles',size=1.25)
lesson('l_water',2,'start','&9Урок 1: вода&r','Всё начинается не с водки.',['Базе нужно &e1000 mB воды&r на партию. Сразу сделайте бесконечный источник и помпу.','&7&oНосить вёдрами можно. Один раз.&r'],'&9Lesson 1: Water&r','It does not start with vodka.',['Each batch of base takes &e1000 mB of water&r. Build an infinite source and a pump first.','&7&oCarrying buckets works. Once.&r'])
lesson('l_ratio',4,'l_water','&9Урок 2: пропорции&r','Математика трезвая.',['Партия даёт &e750 mB&r базы, котёл берёт &e1000 mB&r.','&e4 партии&r = &e3 варки&r и 1000 mB барды. Миксеров нужно больше, чем котлов.'],'&9Lesson 2: Ratios&r','Sober mathematics.',['A batch gives &e750 mB&r of base, the boiler takes &e1000 mB&r.','&e4 batches&r = &e3 boils&r and 1000 mB of stillage. Build more mixers than boilers.'])
lesson('l_waste',6,'l_ratio','&9Урок 3: отходы&r','Полный бак останавливает завод.',['Барду и сивушное масло надо постоянно отводить: на переработку или в большой бак.','&7&oЗавод не знает слова «потом».&r'],'&9Lesson 3: Waste&r','A full tank stops the plant.',['Keep draining stillage and fusel oil into processing or a large tank.','&7&oThe factory does not understand “later”.&r'])
lesson('l_filter',8,'l_waste','&9Урок 4: фильтры&r','Миксер старателен, но не телепат.',['Ставьте фильтр на чашу: из крепкого алкоголя выходит и этанол, и ректификат.','Из чаши с двумя жидкостями качайте &6умными трубами&r.'],'&9Lesson 4: Filters&r','The Mixer is diligent, not psychic.',['Set a Basin filter: spirits can become ethanol or rectified spirit.','Use &6Smart Pipes&r when a Basin holds two fluids.'])
lesson('l_buffer',10,'l_filter','&9Урок 5: буфер&r','Бак перед носиком спасает смену.',['Между котлом и потребителем поставьте бак. Варка идёт партиями, а сборка механизмов не ждёт.'],'&9Lesson 5: Buffer&r','A tank before the Spout saves the shift.',['Put a tank between the boiler and its users. Brewing comes in batches, assembly does not wait.'])
lesson('l_math',12,'l_buffer','&9Урок 6: норма расхода&r','Сколько пьёт завод.',['&e1000 mB водки&r = 4 сборки точного механизма.','&e1000 mB рома&r = 10 прочных листов.','&e1000 mB крепкого&r = 250 mB чистого спирта = 20 чистого кремния.'],'&9Lesson 6: Consumption&r','How much the factory drinks.',['&e1000 mB vodka&r = 4 Precision Mechanism runs.','&e1000 mB rum&r = 10 Sturdy Sheets.','&e1000 mB spirit&r = 250 mB pure spirit = 20 pure silicon.'])
lesson('l_end',14,'l_math','&9Урок 7: большой заказ&r','Настойки не терпят экономии.',['На цепочку из трёх настоек нужно &e4000 mB крепкого алкоголя&r и по 4 слитка каждого металла.','Этого хватает на 4 бутылки для Всефляги.','&7&oДиплом технолога не выдаётся. Только квест.&r'],'&9Lesson 7: The Big Order&r','Tinctures forbid thrift.',['The three tinctures take &e4000 mB of spirit&r and 4 ingots of each metal.','That fills the 4 bottles for the Flask.','&7&oNo diploma is issued. Only a quest.&r'])

JOKES={
 'start':('Техника безопасности: не пить то, чем смазываете.','Safety rule: do not drink what you lubricate with.'),
 'tube':('Хрупкая, прозрачная и уже кому-то нужная.','Fragile, transparent and already wanted by someone.'),
 'ctrl':('«На глаз» было отменено после третьего пожара.','“By eye” was discontinued after the third fire.'),
 'boiler':('Гордость цеха. Руками не трогать, особенно горячими.','Pride of the workshop. Do not touch, especially while it glows.'),
 'base':('Пахнет так, будто наука близко.','Smells like science is near.'),
 'vodka':('Прозрачна, как намерения инженера до первого квеста.','As clear as an engineer’s intentions before the first quest.'),
 'whiskey':('Чем дольше ждёшь, тем умнее выглядишь.','The longer you wait, the wiser you look.'),
 'rum':('Пираты одобряют. Листы тоже.','Pirates approve. So do the sheets.'),
 'beer':('Технически это тоже топливо для инженера.','Technically, this is also engineer fuel.'),
 'barrel':('Единственный работник, которому платят за то, что он стоит.','The only worker paid to stand still.'),
 'ferm':('Сок уже передумал быть соком.','The juice has reconsidered being juice.'),
 'grapes':('Сбор вручную развивает уважение к автоматизации.','Harvesting by hand builds respect for automation.'),
 'cellar':('Сорт случайный. Сомелье называют это характером.','The variety is random. Sommeliers call it character.'),
 'mech':('Пьяный инженер никогда не лжёт: водка, молоток, и вот точный механизм.','A drunk engineer never lies: vodka, a hammer, and there is your Precision Mechanism.'),
 'sheet':('Лава, ром, пресс. ГОСТ молчит.','Lava, rum, press. The standards committee has no comment.'),
 'ethanol':('Пить нельзя, перегонять можно. Запятая на месте.','Do not drink, do distil. Mind the comma.'),
 'straw':('Всполох просил трубочку. Кто мы такие, чтобы отказать?','The Blaze asked for a straw. Who are we to refuse?'),
 'stillage':('Выбросить жалко, нюхать тоже.','Too good to dump, too bad to smell.'),
 'fusel':('Название честно предупреждает.','The name is an honest warning.'),
 'bearing':('Несмазанный пропеллер — это просто вентилятор с амбициями.','An ungreased propeller is just a fan with ambitions.'),
 'lacquer':('Дирижабль пахнет, зато летит.','The airship smells, but it flies.'),
 'pure':('Настолько чистый, что ему неловко в вашем цеху.','So pure it feels awkward in your workshop.'),
 'silicon':('Кремний принял ванну. Впервые в жизни.','The silicon had a bath. Its first ever.'),
 'flask':('Бездонная. Комиссия по охране труда вышла из чата.','Bottomless. The safety committee has left the chat.'),
 'measure':('Завод работает круглосуточно. Вам не обязательно.','The factory runs all night. You do not have to.'),
 'brine':('Главное химическое открытие этой сборки.','The greatest chemical discovery in this pack.'),
}
for d in Q:
    if d['key'] in JOKES:
        for loc,j in zip(('ru','en'),JOKES.pop(d['key'])):
            title,sub,desc=d[loc]; d[loc]=(title,sub,list(desc)+['','&7&o'+j+'&r'])
assert not JOKES, JOKES

add('one_ethanol',14,0,None,['ethanol'],T('&aОдин этанол на всех&r','Конец ведёрного зоопарка.',['Immersive Engineering, Modern Industrialization и PneumaticCraft теперь производят &eодин и тот же этанол&r.','Его принимают машины всех трёх модов и биогенератор Mekanism.','Биоэтанол Create Crafts & Additions остался отдельным топливом.','','&7&oТри мода договорились. Дипломаты в шоке.&r'],'&aOne Ethanol to Rule Them&r','The end of the bucket zoo.',['Immersive Engineering, Modern Industrialization and PneumaticCraft now produce &ethe same ethanol&r.','Machines of all three accept it, and so does the Mekanism Bio-Generator.','Create Crafts & Additions bioethanol stays a separate fuel.','','&7&oThree mods agreed. Diplomats are stunned.&r']),icon='immersiveengineering:ethanol_bucket')

# --- жмых ---
q('grappa',2,7.25,'kubejs:grappa_bottle',['pomace'],
 ('&6Граппа&r','Жмых ещё не всё сказал.',['&6Миксер с нагревом&r: 500 mB воды и 4 жмыха дают &e500 mB граппы&r.','Разлейте носиком: &e250 mB&r на бутылку. Считается крепкой: годится на этанол, ректификат и в горелку.','','&7&oИтальянцы называют это традицией, инженеры — безотходностью.&r']),
 ('&6Grappa&r','The pomace has more to say.',['&6Heated Mixer&r: 500 mB water and 4 pomace make &e500 mB grappa&r.','Bottle it with a Spout, &e250 mB&r each. It counts as a spirit: ethanol, rectification and burner fuel.','','&7&oItalians call it tradition, engineers call it zero waste.&r']),xp=50)
q('grape_oil',4,7.25,'immersiveengineering:plantoil_bucket',['pomace'],
 ('&eВиноградное масло&r','Выжать до последней капли.',['&6Пресс над чашей&r: 4 жмыха дают &e250 mB растительного масла&r IE.','Масло и этанол из спирта вместе дают биодизель.']),
 ('&eGrape Seed Oil&r','Squeeze out the last drop.',['&6Press over a Basin&r: 4 pomace make &e250 mB&r of IE plant oil.','Plant oil plus ethanol from your spirits makes biodiesel.']),icon='create:mechanical_press')
q('pomace_fuel',0,7.25,None,['pomace'],
 ('&aЖмых в топливо&r','Жернов не привередлив.',['&6Жернов&r перемалывает 1 жмых в &e1 биотопливо&r Mekanism.']),
 ('&aPomace Fuel&r','The Millstone is not picky.',['A &6Millstone&r grinds 1 pomace into &e1 Mekanism Bio Fuel&r.']),icon='mekanism:bio_fuel')

# --- розлив и отходы ---
def a(key,x,y,task,dep,rt,rs,rd,et,es,ed,**kw): q(key,x,y,task,[dep],(rt,rs,rd),(et,es,ed),**kw)
a('bottle_line',6,-7.5,'create:spout','boiler','&6Линия розлива&r','Руками разливают только на дегустации.',['Лента, над ней &6носик&r с трубой от котла, на ленту пустые бутылки.','В конце ленты &6воронка&r в склад. Бутылка берёт &e250 mB&r.'],'&6Bottling Line&r','Hand pouring is for tastings.',['A belt with a &6Spout&r fed from the boiler, empty bottles on the belt.','End it with a &6Funnel&r into storage. A bottle takes &e250 mB&r.'])
a('drain',8.5,-7.5,'create:item_drain','bottle_line','&bОбратный слив&r','Склад бутылок тоже резервуар.',['&6Сливная решётка&r возвращает из бутылки &e250 mB&r и пустую бутылку.','Работает для Alcohol Industry, граппы и настоек. Вино Winery не сливается.'],'&bDraining Back&r','A bottle store is a tank too.',['An &6Item Drain&r returns &e250 mB&r and the empty bottle.','Works for Alcohol Industry drinks, grappa and tinctures. Winery wine cannot be drained.'])
a('auto_cellar',4,3.5,'create:andesite_funnel','cellar','&6Погреб на автомате&r','Сомелье заменён воронкой.',['Подавайте жмых воронками, забирайте бутылки снизу или воронкой на склад.','Сортируйте вина &6латунными воронками с фильтром&r.'],'&6Automated Cellar&r','The sommelier was replaced by a funnel.',['Feed pomace with funnels and pull bottles out into storage.','Sort wines with filtered &6Brass Funnels&r.'])
a('mi_lub',6,14.5,'modern_industrialization:lubricant_bucket','fusel','&eСмазка для MI&r','Станки тоже хотят внимания.',['&6Миксер с нагревом&r: 500 mB сивушного масла и глина дают &e250 mB смазки&r Modern Industrialization.'],'&eMI Lubricant&r','Machines want attention too.',['&6Heated Mixer&r: 500 mB fusel oil and clay make &e250 mB&r of Modern Industrialization lubricant.'])
a('pnc_lub',8,14.5,'pneumaticcraft:lubricant_bucket','fusel','&eСмазка для PneumaticCraft&r','Давление любит скольжение.',['&6Миксер с нагревом&r: 500 mB сивушного масла и редстоун дают &e250 mB смазки&r.'],'&ePneumaticCraft Lubricant&r','Pressure likes it slippery.',['&6Heated Mixer&r: 500 mB fusel oil and redstone make &e250 mB&r.'])
a('compost',6,9,'farmersdelight:organic_compost','stillage','&2Компост из барды&r','Ферма кормит завод, завод кормит ферму.',['Миксер: &e500 mB барды&r и земля дают &eорганический компост&r.'],'&2Stillage Compost&r','The farm feeds the plant, the plant feeds the farm.',['Mixer: &e500 mB stillage&r and dirt make &eorganic compost&r.'])
a('fusel_fuel',8,12.5,None,'fusel','&cСивуха в топку&r','Пахнет, но горит.',['Сивушное масло горит в горелке всполоха через соломинку, &eвдвое слабее&r крепкого алкоголя.'],'&cFusel in the Furnace&r','It smells, but it burns.',['Fusel oil burns in a strawed Blaze Burner at &ehalf&r the value of spirits.'],icon='createaddition:straw')
a('waste_map',0,10.5,None,'stillage','&9Карта отходов&r','Ничего не выливать.',['&6Барда&r: костная мука, биотопливо, компост, рассол.','&6Сивушное масло&r: смазки (машинная, MI, PneumaticCraft), каучук, смола, лак, топливо.','&6Чистый спирт&r: кремний, этен, настойки.','&6Жмых&r: вино, граппа, масло, биотопливо.'],'&9Waste Map&r','Pour nothing away.',['&6Stillage&r: bone meal, bio fuel, compost, brine.','&6Fusel oil&r: lubricants (machine, MI, PneumaticCraft), rubber, resin, lacquer, fuel.','&6Pure spirit&r: silicon, ethene, tinctures.','&6Pomace&r: wine, grappa, oil, bio fuel.'],shape='square',icon='create:goggles')

# --- writing ---
S=json.dumps
def S_(s): return json.dumps(s,ensure_ascii=False)
chap=hid('chapter'); group='345801DAE9BD6E39'
orders=[]
for f in glob.glob(REPO+'/chapters/*.snbt'):
    t=open(f,encoding='utf-8').read()
    if re.search(r'^\s*group: "%s"'%group,t,re.M):
        orders+=[int(v) for v in re.findall(r'^\s*order_index: (\d+)',t,re.M)]
L=['{','\tdefault_hide_dependency_lines: false','\tdefault_quest_shape: "circle"','\tfilename: "alcohol"',f'\tgroup: "{group}"',
   '\ticon: { id: "alcohol_industry:vodka" }',f'\tid: "{chap}"',f'\torder_index: {max(orders)+1}','\tquest_links: [ ]','\tquests: [']
lang={'ru_ru':[],'en_us':[]}
for d in Q:
    k=d['key']; L.append('\t\t{')
    if d['deps']: L.append('\t\t\tdependencies: [%s]'%' '.join(S(hid(x)) for x in d['deps']))
    if d['icon']: L.append('\t\t\ticon: { id: "%s" }'%d['icon'])
    L.append(f'\t\t\tid: "{hid(k)}"')
    L.append('\t\t\trewards: [')
    for i,(it,n) in enumerate(d['rew']):
        L.append(f'\t\t\t\t{{ count: {n}, id: "{hid(k+"r"+str(i))}", item: {{ count: 1, id: "{it}" }}, type: "item" }}')
    L.append(f'\t\t\t\t{{ id: "{hid(k+"xp")}", type: "xp", xp: {d["xp"]} }}')
    L.append('\t\t\t]')
    if d['shape']: L.append(f'\t\t\tshape: "{d["shape"]}"')
    L.append(f'\t\t\tsize: {float(d["size"])}d')
    t=d['task']; tid=hid(k+'t')
    if t is None: task=f'id: "{tid}", type: "checkmark"'
    elif isinstance(t,list): task=''
    elif isinstance(t,tuple):
        task=f'id: "{tid}", item: {{ components: {{ "ftbfiltersystem:filter": "{t[1]}" }}, count: 1, id: "ftbfiltersystem:smart_filter" }}, type: "item"'
    else: task=f'id: "{tid}", item: {{ count: 1, id: "{t}" }}, type: "item"'
    if isinstance(t,list):
        task=' }\n\t\t\t\t{ '.join(f'id: "{hid(k+"t"+str(i))}", item: {{ count: 1, id: "{v}" }}, type: "item"' for i,v in enumerate(t))
    L+=[f'\t\t\ttasks: [{{ {task} }}]',f'\t\t\tx: {float(d["x"])}d',f'\t\t\ty: {float(d["y"])}d','\t\t}']
    for loc,key in (('ru_ru','ru'),('en_us','en')):
        title,sub,desc=d[key]; h=hid(k)
        lang[loc]+=[f'\tquest.{h}.title: {S_(title)}',f'\tquest.{h}.quest_subtitle: {S_(sub)}',f'\tquest.{h}.quest_desc: [',*['\t\t'+S_(x) for x in desc],'\t]']
        if isinstance(t,tuple): lang[loc].append(f'\ttask.{tid}.title: {S_(title)}')
L+=['\t]','}']
os.makedirs(OUT+'/chapters',exist_ok=True)
open(OUT+'/chapters/alcohol.snbt','w',encoding='utf-8').write('\n'.join(L)+'\n')
for loc,title in (('ru_ru','&6Алкогольная индустрия&r'),('en_us','&6Alcohol Industry&r')):
    os.makedirs(f'{OUT}/lang/{loc}/chapters',exist_ok=True)
    open(f'{OUT}/lang/{loc}/chapters/alcohol.snbt','w',encoding='utf-8').write('{\n'+'\n'.join(lang[loc])+'\n}\n')
    src=open(f'{REPO}/lang/{loc}/chapter.snbt',encoding='utf-8').read().rstrip()
    assert src.endswith('}')
    open(f'{OUT}/lang/{loc}/chapter.snbt','w',encoding='utf-8').write(src[:-1].rstrip()+f'\n\tchapter.{chap}.title: {S_(title)}\n}}\n')

# --- checks ---
ids=[hid('chapter')]+[hid(d['key']) for d in Q]+re.findall(r'id: "([0-9A-F]{16})"','\n'.join(L[9:]))
allrepo=set()
for f in glob.glob(REPO+'/**/*.snbt',recursive=True): allrepo|=set(re.findall(r'\b[0-9A-F]{16}\b',open(f,encoding='utf-8').read()))
keys=[d['key'] for d in Q]
assert len(keys)==len(set(keys)) and all(x in keys for d in Q for x in d['deps'])
assert not ({hid('chapter')}|{hid(k) for k in keys})&allrepo
text='\n'.join(L)
known={}
for ns,root in (('alcohol_industry','alcohol_industry-3.0'),('create_winery','create_winery-2.0.3-neoforge-1.21.1')):
    known[ns]=set(os.path.basename(p)[:-5] for p in glob.glob(f'/home/claude/m/{root}/assets/{ns}/models/item/*.json'))
bad=[f'{n}:{i}' for n,i in re.findall(r'(alcohol_industry|create_winery):([a-z_0-9]+)',text) if i not in known[n] and i!='grape_pomaces' and i not in('red_wines','white_wines')]
o=collections.Counter((d['x'],d['y']) for d in Q)
print('quests',len(Q),'order',max(orders)+1,'unknown items',sorted(set(bad)),'overlaps',[k for k,v in o.items() if v>1])
