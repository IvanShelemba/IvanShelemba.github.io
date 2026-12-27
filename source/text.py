# All texts, (Ukrainian, English)
MAIL='shelemba.dev@gmail.com';GH='https://github.com/IvanShelemba';LI='https://www.linkedin.com/in/ivan-shelemba-541043209/'
NAME=('Іван Шелемба','Ivan Shelemba')
ROLE=('Full stack інженер','Full stack engineer')
BIO=[('Проєктую й розвиваю вебплатформи на .NET, Angular та AWS. З 2021 року працюю в Abto Software.','I design and build web platforms with .NET, Angular and AWS. Since 2021 I have worked at Abto Software.'),
('Останній рік більше займаюся архітектурою та інфраструктурою: побудував із нуля платформу для кількох проєктів і середовищ, відповідаю за її масштабування, безпеку та моніторинг.','Over the last year my focus has moved to architecture and infrastructure. I built a platform from scratch that serves several projects and environments, and I look after its scaling, security and monitoring.'),
('У вільний час роблю стратегію CrownWeave та розширення для браузера SiteShade.','In my free time I make a strategy game, CrownWeave, and a browser extension, SiteShade.')]
NOW=[(('Робота','Work'),('Software Engineer, Abto Software','Software Engineer, Abto Software')),
(('Основне','Main tools'),('.NET, Angular, PostgreSQL, AWS, Terraform','.NET, Angular, PostgreSQL, AWS, Terraform')),
(('Освіта','Education'),('Магістр, Львівська політехніка','Master’s degree, Lviv Polytechnic')),
(('Мови','Languages'),('Українська, англійська','Ukrainian, English'))]
CW=('Покрокова стратегія про давній світ, у якому сусіди пам’ятають кожну зраду. Роблю її сам для Windows та Android.','A turn-based strategy set in the ancient world, where neighbours remember every betrayal. I make it on my own for Windows and Android.')
SS=('Розширення для Chrome, яке дає темну тему сайтам, що її не мають. Кожен колір добирається заново, без інверсії.','A Chrome extension that gives a dark theme to sites that have none. Every colour is chosen anew, with no inversion.')
HL=[(('Платформа з нуля','A platform from scratch'),('Багато клієнтів і середовищ, ідемпотентні операції, ізоляція збоїв.','Many tenants and environments, idempotent operations, contained failures.')),
(('Навантаження','Load'),('Terraform, автоскейлінг, read-репліки, кеші, оптимізація PostgreSQL.','Terraform, autoscaling, read replicas, caching, PostgreSQL tuning.')),
(('Спостережуваність','Observability'),('Трасування через усі мікросервіси, моніторинг, сповіщення про збої.','Tracing across all microservices, monitoring, failure alerts.')),
(('Команда','Team'),('Веду частину команди, проводжу технічні співбесіди, менторю.','I lead part of the team, run technical interviews and mentor.'))]
EXP=[(('Платформа й архітектура','Platform and architecture'),[
('Спроєктував і побудував із нуля внутрішню платформу, спільну для кількох проєктів і середовищ.','Designed and built from scratch an internal platform shared by several projects and environments.'),
('Вона обслуговує багато клієнтів, тому окремо пропрацював ізоляцію даних та обмеження наслідків збою (blast radius).','It serves many tenants, so data isolation and limiting the blast radius of a failure were designed in separately.'),
('Зробив операції ідемпотентними: повторний запит не змінює результату.','Made operations idempotent, so a repeated request does not change the result.'),
('Розробив підхід до міграції даних.','Worked out an approach to data migration.')]),
(('Інфраструктура й продуктивність','Infrastructure and performance'),[
('Описую інфраструктуру в Terraform, налаштував автоскейлінг.','Describe infrastructure in Terraform and set up autoscaling.'),
('Перевів частину читань на read-репліку PostgreSQL і врахував читання одразу після запису (read-after-write).','Moved part of the reads to a PostgreSQL read replica and handled read-after-write consistency.'),
('Проводжу тестування навантаження, оптимізую запити, додав кешування.','Run performance tests, tune queries and added caching.'),
('Супроводжую CI/CD та розгортання.','Look after CI/CD pipelines and deployments.')]),
(('Безпека й спостережуваність','Security and observability'),[
('Побудував конвеєр завантаження файлів із перевіркою на віруси.','Built a file upload pipeline with virus scanning.'),
('Провів correlation ID і трасування через усі мікросервіси, упорядкував журнали.','Carried correlation IDs and tracing through all microservices and put logging in order.'),
('Налаштував моніторинг і сповіщення в реальному часі про збої та незвичне навантаження.','Set up monitoring and real-time alerts for failures and unusual load.'),
('Впроваджував авторизацію через Okta та рішення на основі ASP.NET Identity.','Implemented authorization with Okta and with a custom solution based on ASP.NET Identity.')]),
(('Інструменти на основі LLM','LLM-based tools'),[
('Додав у внутрішню платформу помічника на основі мовної моделі. Ним можуть користуватися й колеги без технічного досвіду.','Added an assistant based on a language model to the internal platform. Colleagues without a technical background can use it too.')]),
(('Вебплатформи','Web platforms'),[
('Оновив проєкт з Angular 10 до 18 і перевів його на Signals.','Upgraded a project from Angular 10 to 18 and moved it to Signals.'),
('Зробив оплати, повернення коштів і квитки через Stripe, інтеграції з Mapbox, SendGrid і Sendbird.','Built payments, refunds and ticketing with Stripe, and integrations with Mapbox, SendGrid and Sendbird.'),
('Частково розділив моноліт на мікросервіси, додав динамічні форми та feature flags.','Split part of a monolith into microservices, added dynamic forms and feature flags.')]),
(('Команда','Team'),[
('Веду частину команди, беру участь в архітектурних рішеннях, проводжу технічні співбесіди, менторю.','Lead part of the team, take part in architecture decisions, run technical interviews and mentor.')])]
HOB=('У 2026 році почав робити ігри. CrownWeave дає змогу працювати з тим, чого немає на роботі: процедурною генерацією світу, шейдерами, моделями в Blender, ботами та мережевою грою.','In 2026 I started making games. CrownWeave lets me work on things I do not meet at work: procedural worlds, shaders, Blender models, computer opponents and network play.')
SK=[(('Сервер','Back end'),('C#, .NET, ASP.NET Core, EF Core, SignalR','C#, .NET, ASP.NET Core, EF Core, SignalR')),
(('Інтерфейс','Front end'),('Angular, TypeScript, RxJS, NgRx, NGXS','Angular, TypeScript, RxJS, NgRx, NGXS')),
(('Дані','Data'),('PostgreSQL, MongoDB, read-репліки, кешування','PostgreSQL, MongoDB, read replicas, caching')),
(('Хмара','Cloud'),('AWS (Lambda, Batch, SQS, SNS, S3), Terraform, CI/CD','AWS (Lambda, Batch, SQS, SNS, S3), Terraform, CI/CD')),
(('Експлуатація','Operations'),('Трасування, журнали, моніторинг, тести навантаження','Tracing, logging, monitoring, performance testing')),
(('Ігри','Games'),('Unity, Blender, HLSL','Unity, Blender, HLSL'))]
LP=('Національний університет «Львівська політехніка»','Lviv Polytechnic National University')
EDU=[('2022–2023',('Магістр, програмна інженерія','Master’s degree, software engineering'),LP),('2019–2022',('Бакалавр, програмна інженерія','Bachelor’s degree, software engineering'),LP),('2015–2019',('Молодший спеціаліст','Associate degree'),('Закарпатський машинобудівний коледж','Transcarpathian Mechanical Engineering College'))]
NOTES=[('read-replica','2026-12-27',('Read-репліка та читання одразу після запису','Read replicas and reading your own writes'),('Які запити можна віддати репліці й як не показати застарілі дані.','Which queries a replica can take, and how not to show stale data.'),[
('Read-репліка знімає з основної бази частину навантаження, але відстає від неї: зазвичай на мілісекунди, під навантаженням на секунди. Користувач зберігає форму, сторінка перечитує дані з репліки й показує старе значення.','A read replica takes load off the primary database, but it lags behind: usually by milliseconds, under load by seconds. A user saves a form, the page reads the data back from the replica and shows the old value.'),
('Тож головне питання не в тому, як підключити репліку, а в тому, які запити можна на неї відправити.','So the main question is not how to connect a replica but which queries may go to it.'),
('#Що куди','#What goes where'),
('Запис і все, що читається в тій самій транзакції, лишається на основній базі. Звіти, пошук і списки, де секундна затримка нікому не шкодить, ідуть на репліку. Решту вирішує контекст запиту.','Writes, and everything read in the same transaction, stay on the primary. Reports, search and lists, where a second of delay hurts nobody, go to the replica. The context of the request decides the rest.'),
('#Два способи не показати старе','#Two ways to avoid stale reads'),
('Простий: після запису кілька секунд спрямовувати читання цього користувача на основну базу. Позначку про запис треба тримати в спільному сховищі або cookie, бо наступний запит може прийти на інший екземпляр сервісу.','The simple one: after a write, send that user’s reads to the primary for a few seconds. The mark has to live in shared storage or a cookie, because the next request may reach another instance of the service.'),
('Точний: запам’ятати позицію журналу після запису (<code>pg_current_wal_lsn</code>) і перевірити, чи репліка до неї дійшла (<code>pg_last_wal_replay_lsn</code>). Якщо ні, читати з основної бази.','The exact one: remember the log position after the write (<code>pg_current_wal_lsn</code>) and check whether the replica has reached it (<code>pg_last_wal_replay_lsn</code>). If not, read from the primary.'),
('#Про що легко забути','#What is easy to forget'),
('Репліка може зникнути або надовго відстати. Потрібні метрика затримки, автоматичне повернення читань на основну базу й запас потужності на цей випадок. Інакше збій репліки стане збоєм усієї системи.','A replica can disappear or fall far behind. You need a lag metric, an automatic return of reads to the primary, and spare capacity for that moment. Otherwise a replica failure becomes a failure of the whole system.')]),
('rival-turns','2026-12-25',('Ходи суперників без паузи','Opponent turns without a pause'),('Як винести роботу ботів із кінця ходу й не втратити цілісності світу.','Moving the work of computer opponents out of the end of a turn while keeping the world consistent.'),[
('У CrownWeave комп’ютерні суперники спершу ходили всі разом наприкінці ходу, і на великій карті це давало помітну паузу. Вимір показав, що близько 94 % часу йде на пошук шляхів: для кожної клітинки він перебирав землі всіх міст.','In CrownWeave computer opponents first moved all together at the end of a turn, and on a large map this caused a visible pause. A measurement showed that about 94% of the time went to pathfinding: for every hex it searched the land of all cities.'),
('Тепер міста самі ведуть таблицю своїх клітинок, тож власника видно одразу, а пошук зупиняється, щойно знайшов ціль.','Now cities keep a table of their own hexes, so the owner is known at once, and the search stops as soon as it finds the target.'),
('#Дрібні кроки','#Small steps'),
('Суперники починають думати на початку ходу, а не наприкінці. Після кожного юніта чи міста сервер відпочиває втричі довше, ніж тривав сам крок, тому робота розподілена рівномірно.','Opponents start thinking at the beginning of a turn, not at the end. After every unit or city the server rests three times as long as the step took, so the work is spread evenly.'),
('#Узгодженість','#Consistency'),
('Між кроками світ може змінитися. Тому перед кожним наказом бот перевіряє, чи цей юніт або місто ще його, а сервер пропускає наказ через ті самі правила, що й накази людей. Порядок наказів визначає сервер, тож світ у всіх гравців однаковий.','The world can change between steps. So before every order the bot checks that the unit or city is still its own, and the server passes the order through the same rules as orders from people. The server decides the order of commands, so all players have the same world.')]),
('deterministic-rules','2026-11-28',('Правила гри, які не залежать від рушія','Game rules that do not depend on the engine'),('Детермінована симуляція в окремій бібліотеці .NET.','A deterministic simulation in a separate .NET library.'),[
('У стратегії найбільше коду не в графіці, а в правилах: економіка, бій, суперники. Якщо цей код живе всередині Unity, його не перевірити без редактора й важко відтворити на іншому пристрої.','Most of the code in a strategy game is not graphics but rules: economy, combat, opponents. If that code lives inside Unity, it cannot be tested without the editor and is hard to reproduce on another device.'),
('Тому логіка CrownWeave лежить в окремій збірці, де Unity недоступна. Рушій малює карту й перетворює дії гравця на команди. Кожну команду спершу перевіряють, а потім застосовують до світу.','That is why the logic of CrownWeave sits in a separate assembly where Unity is not available. The engine draws the map and turns the player’s actions into commands. Each command is first validated and then applied to the world.'),
('#Однаковий результат усюди','#The same result everywhere'),
('Однакові команди мають давати однаковий світ і на телефоні, і на комп’ютері. Арифметика з рухомою комою цього не гарантує, тому в правилах лише цілі числа та фіксована кома. Стан генератора випадкових чисел зберігається разом зі світом.','The same commands must give the same world on a phone and on a computer. Floating-point arithmetic does not guarantee that, so the rules use only integers and fixed point. The state of the random number generator is saved with the world.'),
('#Що це дало','#What it gives'),
('Тести йдуть без Unity, а симулятор проганяє партії між ботами, щоб перевірити баланс. Ціна теж є: для кожної нової дії потрібні команда, обробник і реєстрація.','Tests run without Unity, and a simulator plays games between bots to check the balance. There is a price too: every new action needs a command, a handler and a registration.')])]
# picture captions, alt
PIC={
'realm':(('Держава надвечір','A realm in the evening'),('Карта гри надвечір: три міста, джунглі, пустеля, річки та мінікарта','Game map in the evening: three cities, jungle, desert, rivers and a minimap')),
'hills':(('Гори, пустеля й луки','Mountains, desert and grassland'),('Засніжені гори, руда пустеля, жовті луки й дві річки','Snowy mountains, a red desert, yellow grassland and two rivers')),
'shore':(('Північний берег','Northern shore'),('Зелений берег, скелі та крига на півночі','A green shore, rocks and ice in the north')),
'coast':(('Ліс, озера й болота','Forest, lakes and marshes'),('Хвойний ліс, озера й болота біля моря','Conifer forest, lakes and marshes by the sea')),
'fog':(('Перший хід','First turn'),('Клаптик відомої землі серед темного туману','A patch of known land in dark fog')),
'sunken':(('Затонуле місто','Sunken city'),('Руїни затонулого міста під водою біля островів','Ruins of a sunken city under water near islands')),
'walls':(('Місто за муром','A walled city'),('Місто Ясноводи, частково обнесене муром зі смолоскипами','A city partly surrounded by a wall with torches')),
'found':(('Заснування міста','Founding a city'),('Екран заснування військового міста з бонусами та втратами','The screen for founding a military city, with bonuses and penalties')),
'wall':(('Місто біля затоки','A city by the bay'),('Місто з муром біля води на заході сонця','A walled city by the water at sunset')),
'city':(('Панель міста','City panel'),('Панель міста: доходи, населення й черга робіт','City panel: income, population and work queue')),
'build':(('Вибір району','Choosing a district'),('Список районів із ціною та кількістю ходів','List of districts with cost and number of turns')),
'siege':(('Мур уночі','The wall at night'),('Освітлене місто, мур і загони довкола','A lit city, a wall and troops around it')),
'army':(('Армія','Army'),('Панель армії з бомбардою, катапультою та мечником','Army panel with a bombard, a catapult and a swordsman')),
'builder':(('Будівельник','Builder'),('Панель юніта «Будівельник»','Panel of the Builder unit')),
'tech':(('Дерево технологій','Technology tree'),('Гілка мореплавства в дереві технологій','The seafaring branch of the technology tree')),
'wiki':(('Енциклопедія','Encyclopedia'),('Сторінка будівлі в енциклопедії гри','A building page in the game encyclopedia')),
'cyrus':(('Розмова з Киром Великим','Talking to Cyrus the Great'),('Діалог із Киром Великим і три варіанти відповіді','A dialogue with Cyrus the Great and three possible answers')),
}
WIN=[(('Плетена Корона','The Woven Crown'),('Зібрати корону з металу, золота й самоцвітів та вберегти столицю під час коронації.','Weave a crown from metal, gold and gems, then guard your capital during the coronation.')),
(('Завоювання','Conquest'),('Здобути столиці інших правителів і втримати їх.','Take the capitals of other rulers and hold them.')),
(('Тінь','Shadow'),('Виростити шпигуна, який повалить трон без жодної армії.','Raise a spy who can bring down a throne without an army.')),
(('Велич','Greatness'),('Мати найсильнішу державу, коли скінчиться останній хід.','Be the strongest realm when the last turn ends.'))]
SF=[(('Темні сайти не чіпає','Leaves dark sites alone'),('Якщо сайт уже має темну тему, розширення нічого не змінює.','If a site is already dark, the extension changes nothing.')),
(('Обережно з картинками','Careful with pictures'),('Звичайні фото лишаються як є. Графіки, схеми й темні логотипи підлаштовуються під сторінку.','Ordinary photos stay as they are. Charts, diagrams and dark logos are adjusted to the page.')),
(('Для кожного сайту своє','Settings per site'),('Можна мати один вигляд для всіх сайтів, окремий для вибраних або додати сайт у винятки.','One look for every site, a separate one for some, or an exception for a site you want untouched.')),
(('Без білого спалаху','No white flash'),('Розширення пам’ятає сайт, тому тема з’являється одразу.','The extension remembers a site, so the theme appears at once.'))]
