p='q.py'; t=open(p,encoding='utf-8').read(); assert '# --- уроки и юмор ---' not in t
new=r'''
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
'''
t=t.replace('\n# --- writing ---',new+'\n# --- writing ---'); open(p,'w',encoding='utf-8').write(t)
