import random
import logging
from telegram import Update, ReplyKeyboardMarkup, KeyboardButton
from telegram.ext import Application, CommandHandler, MessageHandler, filters, CallbackContext

TOKEN = '8574407052:AAGr5qsdYNvIvwY65ZVrRJD13rvT4cg3cYI'

# ====================== БАЗА ПОЙТАХТҲО ======================
countries = {
    'Сабук': [
        {"country": "Австралия", "capital": "Канберра"},
        {"country": "Австрия", "capital": "Вена"},
        {"country": "Азербайджан", "capital": "Баку"},
        {"country": "Албания", "capital": "Тирана"},
        {"country": "Алжир", "capital": "Алжир"},
        {"country": "Ангола", "capital": "Луанда"},
        {"country": "Андорра", "capital": "Андорра-ла-Велья"},
        {"country": "Антигуа и Барбуда", "capital": "Сент-Джонс"},
        {"country": "Аргентина", "capital": "Буэнос-Айрес"},
        {"country": "Армения", "capital": "Ереван"},
        {"country": "Афганистан", "capital": "Кабул"},
        {"country": "Багамы", "capital": "Нассау"},
        {"country": "Бангладеш", "capital": "Дакка"},
        {"country": "Барбадос", "capital": "Бриджтаун"},
        {"country": "Бахрейн", "capital": "Манама"},
        {"country": "Беларусь", "capital": "Минск"},
        {"country": "Белиз", "capital": "Бельмопан"},
        {"country": "Бельгия", "capital": "Брюссель"},
        {"country": "Бенин", "capital": "Порто-Ново"},
        {"country": "Болгария", "capital": "София"},
        {"country": "Боливия", "capital": "Сукре"},
        {"country": "Босния и Герцеговина", "capital": "Сараево"},
        {"country": "Ботсвана", "capital": "Габороне"},
        {"country": "Бразилия", "capital": "Бразилиа"},
        {"country": "Бруней", "capital": "Бандар-Сери-Бегаван"},
        {"country": "Буркина-Фасо", "capital": "Уагадугу"},
        {"country": "Бурунди", "capital": "Гитега"},
        {"country": "Бутан", "capital": "Тхимпху"},
        {"country": "Вануату", "capital": "Порт-Вила"},
        {"country": "Ватикан", "capital": "Ватикан"},
        {"country": "Великобритания", "capital": "Лондон"},
        {"country": "Венгрия", "capital": "Будапешт"},
        {"country": "Венесуэла", "capital": "Каракас"},
        {"country": "Вьетнам", "capital": "Ханой"},
        {"country": "Габон", "capital": "Либревиль"},
        {"country": "Гайана", "capital": "Джорджтаун"},
        {"country": "Гаити", "capital": "Порт-о-Пренс"},
        {"country": "Гамбия", "capital": "Банжул"},
        {"country": "Гана", "capital": "Аккра"},
        {"country": "Гватемала", "capital": "Гватемала"},
        {"country": "Гвинея", "capital": "Конакри"},
        {"country": "Гвинея-Бисау", "capital": "Бисау"},
        {"country": "Германия", "capital": "Берлин"},
        {"country": "Гондурас", "capital": "Тегусигальпа"},
        {"country": "Гренада", "capital": "Сент-Джорджес"},
        {"country": "Греция", "capital": "Афины"},
        {"country": "Грузия", "capital": "Тбилиси"},
        {"country": "Дания", "capital": "Копенгаген"},
        {"country": "Джибути", "capital": "Джибути"},
        {"country": "Доминика", "capital": "Розо"},
        {"country": "Доминиканская Республика", "capital": "Санто-Доминго"},
        {"country": "Египет", "capital": "Каир"},
        {"country": "Замбия", "capital": "Лусака"},
        {"country": "Зимбабве", "capital": "Хараре"}
    ],
    'Миёна': [
        {"country": "Израиль", "capital": "Иерусалим"},
        {"country": "Индия", "capital": "Нью-Дели"},
        {"country": "Индонезия", "capital": "Джакарта"},
        {"country": "Иордания", "capital": "Амман"},
        {"country": "Ирак", "capital": "Багдад"},
        {"country": "Иран", "capital": "Тегеран"},
        {"country": "Ирландия", "capital": "Дублин"},
        {"country": "Исландия", "capital": "Рейкьявик"},
        {"country": "Испания", "capital": "Мадрид"},
        {"country": "Италия", "capital": "Рим"},
        {"country": "Йемен", "capital": "Сана"},
        {"country": "Кабо-Верде", "capital": "Прая"},
        {"country": "Казахстан", "capital": "Астана"},
        {"country": "Камбоджа", "capital": "Пномпень"},
        {"country": "Камерун", "capital": "Яунде"},
        {"country": "Канада", "capital": "Оттава"},
        {"country": "Катар", "capital": "Доха"},
        {"country": "Кения", "capital": "Найроби"},
        {"country": "Кипр", "capital": "Никосия"},
        {"country": "Киргизия", "capital": "Бишкек"},
        {"country": "Кирибати", "capital": "Южная Тарава"},
        {"country": "Китай", "capital": "Пекин"},
        {"country": "Колумбия", "capital": "Богота"},
        {"country": "Коморские Острова", "capital": "Морони"},
        {"country": "Конго", "capital": "Браззавиль"},
        {"country": "Корея (Северная)", "capital": "Пхеньян"},
        {"country": "Корея (Южная)", "capital": "Сеул"},
        {"country": "Коста-Рика", "capital": "Сан-Хосе"},
        {"country": "Кот-д’Ивуар", "capital": "Ямусукро"},
        {"country": "Куба", "capital": "Гавана"},
        {"country": "Кувейт", "capital": "Эль-Кувейт"},
        {"country": "Лаос", "capital": "Вьентьян"},
        {"country": "Латвия", "capital": "Рига"},
        {"country": "Лесото", "capital": "Масеру"},
        {"country": "Либерия", "capital": "Монровия"},
        {"country": "Ливан", "capital": "Бейрут"},
        {"country": "Ливия", "capital": "Триполи"},
        {"country": "Литва", "capital": "Вильнюс"},
        {"country": "Лихтенштейн", "capital": "Вадуц"},
        {"country": "Люксембург", "capital": "Люксембург"},
        {"country": "Маврикий", "capital": "Порт-Луи"},
        {"country": "Мавритания", "capital": "Нуакшот"},
        {"country": "Мадагаскар", "capital": "Антананариву"},
        {"country": "Малави", "capital": "Лилонгве"},
        {"country": "Малайзия", "capital": "Куала-Лумпур"},
        {"country": "Мали", "capital": "Бамако"},
        {"country": "Мальдивы", "capital": "Мале"},
        {"country": "Мальта", "capital": "Валлетта"},
        {"country": "Марокко", "capital": "Рабат"},
        {"country": "Маршалловы Острова", "capital": "Маджуро"},
        {"country": "Мексика", "capital": "Мехико"},
        {"country": "Микронезия", "capital": "Паликир"},
        {"country": "Мозамбик", "capital": "Мапуту"},
        {"country": "Молдавия", "capital": "Кишинёв"},
        {"country": "Монако", "capital": "Монако"}
    ],
    'Мушкил': [
        {"country": "Монголия", "capital": "Улан-Батор"},
        {"country": "Мьянма", "capital": "Нейпьидо"},
        {"country": "Намибия", "capital": "Виндхук"},
        {"country": "Науру", "capital": "Ярен"},
        {"country": "Непал", "capital": "Катманду"},
        {"country": "Нигер", "capital": "Ниамей"},
        {"country": "Нигерия", "capital": "Абуджа"},
        {"country": "Нидерланды", "capital": "Амстердам"},
        {"country": "Никарагуа", "capital": "Манагуа"},
        {"country": "Новая Зеландия", "capital": "Веллингтон"},
        {"country": "Норвегия", "capital": "Осло"},
        {"country": "ОАЭ", "capital": "Абу-Даби"},
        {"country": "Оман", "capital": "Маскат"},
        {"country": "Пакистан", "capital": "Исламабад"},
        {"country": "Палау", "capital": "Нгерулмуд"},
        {"country": "Панама", "capital": "Панама"},
        {"country": "Папуа — Новая Гвинея", "capital": "Порт-Морсби"},
        {"country": "Парагвай", "capital": "Асунсьон"},
        {"country": "Перу", "capital": "Лима"},
        {"country": "Польша", "capital": "Варшава"},
        {"country": "Португалия", "capital": "Лиссабон"},
        {"country": "Россия", "capital": "Москва"},
        {"country": "Руанда", "capital": "Кигали"},
        {"country": "Румыния", "capital": "Бухарест"},
        {"country": "Сальвадор", "capital": "Сан-Сальвадор"},
        {"country": "Самоа", "capital": "Апиа"},
        {"country": "Сан-Марино", "capital": "Сан-Марино"},
        {"country": "Сан-Томе и Принсипи", "capital": "Сан-Томе"},
        {"country": "Саудовская Аравия", "capital": "Эр-Рияд"},
        {"country": "Северная Македония", "capital": "Скопье"},
        {"country": "Сейшельские Острова", "capital": "Виктория"},
        {"country": "Сенегал", "capital": "Дакар"},
        {"country": "Сент-Винсент и Гренадины", "capital": "Кингстаун"},
        {"country": "Сент-Китс и Невис", "capital": "Бастер"},
        {"country": "Сент-Люсия", "capital": "Кастри"},
        {"country": "Сербия", "capital": "Белград"},
        {"country": "Сингапур", "capital": "Сингапур"},
        {"country": "Сирия", "capital": "Дамаск"},
        {"country": "Словакия", "capital": "Братислава"},
        {"country": "Словения", "capital": "Любляна"},
        {"country": "Соломоновы Острова", "capital": "Хониара"},
        {"country": "Сомали", "capital": "Могадишо"},
        {"country": "Судан", "capital": "Хартум"},
        {"country": "Суринам", "capital": "Парамарибо"},
        {"country": "США", "capital": "Вашингтон"},
        {"country": "Сьерра-Леоне", "capital": "Фритаун"},
        {"country": "Таджикистан", "capital": "Душанбе"},
        {"country": "Таиланд", "capital": "Бангкок"},
        {"country": "Танзания", "capital": "Додома"},
        {"country": "Того", "capital": "Ломе"},
        {"country": "Тонга", "capital": "Нукуалофа"}
    ]
}
# ====================== ИСПРАВЛЕННАЯ БАЗА ВСЕХ СТРАН (континенты на таджикском) ======================
data = [
    {"country": "Россия", "continent": "Аврупо ва Осиё", "area": 17098246, "population": 143394458},
    {"country": "Канада", "continent": "Амрикои Шимолӣ", "area": 9984670, "population": 40467728},
    {"country": "Соединенные Штаты", "continent": "Амрикои Шимолӣ", "area": 9833517, "population": 349035494},
    {"country": "Китай", "continent": "Осиё", "area": 9596962, "population": 1412914089},
    {"country": "Бразилия", "continent": "Амрикои Ҷанубӣ", "area": 8515767, "population": 213562666},
    {"country": "Австралия", "continent": "Австралия ва Океания", "area": 7686850, "population": 27227096},
    {"country": "Индия", "continent": "Осиё", "area": 3287263, "population": 1476625576},
    {"country": "Аргентина", "continent": "Амрикои Ҷанубӣ", "area": 2780400, "population": 46003734},
    {"country": "Казахстан", "continent": "Осиё", "area": 2724902, "population": 21083626},
    {"country": "Алжир", "continent": "Африка", "area": 2381740, "population": 48028334},
    {"country": "ДР Конго", "continent": "Африка", "area": 2345410, "population": 116452162},
    {"country": "Саудовская Аравия", "continent": "Осиё", "area": 2149690, "population": 35165787},
    {"country": "Мексика", "continent": "Амрикои Шимолӣ", "area": 1972550, "population": 132997658},
    {"country": "Индонезия", "continent": "Осиё", "area": 1904556, "population": 287886782},
    {"country": "Судан", "continent": "Африка", "area": 1886068, "population": 53282719},
    {"country": "Ливия", "continent": "Африка", "area": 1759540, "population": 7120000},
    {"country": "Иран", "continent": "Осиё", "area": 1648000, "population": 93168497},
    {"country": "Монголия", "continent": "Осиё", "area": 1566600, "population": 3400000},
    {"country": "Перу", "continent": "Амрикои Ҷанубӣ", "area": 1285220, "population": 34922148},
    {"country": "Чад", "continent": "Африка", "area": 1284000, "population": 21560380},
    {"country": "Нигер", "continent": "Африка", "area": 1266700, "population": 28814878},
    {"country": "Ангола", "continent": "Африка", "area": 1246700, "population": 40215179},
    {"country": "Мали", "continent": "Африка", "area": 1240000, "population": 25932275},
    {"country": "ЮАР", "continent": "Африка", "area": 1219912, "population": 65453084},
    {"country": "Колумбия", "continent": "Амрикои Ҷанубӣ", "area": 1138910, "population": 53936226},
    {"country": "Эфиопия", "continent": "Африка", "area": 1127127, "population": 138902185},
    {"country": "Боливия", "continent": "Амрикои Ҷанубӣ", "area": 1098580, "population": 12749291},
    {"country": "Мавритания", "continent": "Африка", "area": 1030700, "population": 5000000},
    {"country": "Египет", "continent": "Африка", "area": 1001450, "population": 120101175},
    {"country": "Танзания", "continent": "Африка", "area": 948087, "population": 72563780},
    {"country": "Нигерия", "continent": "Африка", "area": 923768, "population": 242431832},
    {"country": "Венесуэла", "continent": "Амрикои Ҷанубӣ", "area": 912050, "population": 28633711},
    {"country": "Намибия", "continent": "Африка", "area": 825418, "population": 3000000},
    {"country": "Пакистан", "continent": "Осиё", "area": 803940, "population": 259299791},
    {"country": "Мозамбик", "continent": "Африка", "area": 801590, "population": 36639851},
    {"country": "Турция", "continent": "Осиё ва Аврупо", "area": 780580, "population": 87926082},
    {"country": "Чили", "continent": "Амрикои Ҷанубӣ", "area": 756950, "population": 19945850},
    {"country": "Замбия", "continent": "Африка", "area": 752614, "population": 22521915},
    {"country": "Мьянма", "continent": "Осиё", "area": 678500, "population": 55184819},
    {"country": "Афганистан", "continent": "Осиё", "area": 647500, "population": 45047069},
    {"country": "Южный Судан", "continent": "Африка", "area": 644329, "population": 12436037},
    {"country": "Сомали", "continent": "Африка", "area": 637657, "population": 20305907},
    {"country": "Центральноафриканская Республика", "continent": "Африка", "area": 622984, "population": 6000000},
    {"country": "Мадагаскар", "continent": "Африка", "area": 587040, "population": 33522052},
    {"country": "Кения", "continent": "Африка", "area": 582650, "population": 58636412},
    {"country": "Ботсвана", "continent": "Африка", "area": 581730, "population": 2600000},
    {"country": "Йемен", "continent": "Осиё", "area": 527970, "population": 42961653},
    {"country": "Таиланд", "continent": "Осиё", "area": 514000, "population": 71559614},
    {"country": "Испания", "continent": "Аврупо", "area": 504782, "population": 47850793},
    {"country": "Туркменистан", "continent": "Осиё", "area": 491200, "population": 7736632},
    {"country": "Камерун", "continent": "Африка", "area": 475440, "population": 30640817},
    {"country": "Папуа — Новая Гвинея", "continent": "Австралия ва Океания", "area": 463840, "population": 10947848},
    {"country": "Швеция", "continent": "Аврупо", "area": 449964, "population": 10701047},
    {"country": "Марокко", "continent": "Африка", "area": 446550, "population": 38762441},
    {"country": "Узбекистан", "continent": "Осиё", "area": 425400, "population": 37724223},
    {"country": "Ирак", "continent": "Осиё", "area": 437072, "population": 48007437},
    {"country": "Парагвай", "continent": "Амрикои Ҷанубӣ", "area": 406750, "population": 7000000},
    {"country": "Зимбабве", "continent": "Африка", "area": 390580, "population": 17273580},
    {"country": "Германия", "continent": "Аврупо", "area": 357385, "population": 83644258},
    {"country": "Финляндия", "continent": "Аврупо", "area": 337030, "population": 5600000},
    {"country": "Вьетнам", "continent": "Осиё", "area": 331210, "population": 102177431},
    {"country": "Малайзия", "continent": "Осиё", "area": 330803, "population": 36385115},
    {"country": "Норвегия", "continent": "Аврупо", "area": 324220, "population": 5500000},
    {"country": "Кот-д’Ивуар", "continent": "Африка", "area": 322460, "population": 33494346},
    {"country": "Польша", "continent": "Аврупо", "area": 312685, "population": 37843188},
    {"country": "Оман", "continent": "Осиё", "area": 309500, "population": 5000000},
    {"country": "Италия", "continent": "Аврупо", "area": 302073, "population": 58926166},
    {"country": "Филиппины", "continent": "Осиё", "area": 300000, "population": 117724471},
    {"country": "Эквадор", "continent": "Амрикои Ҷанубӣ", "area": 283560, "population": 18444506},
    {"country": "Буркина-Фасо", "continent": "Африка", "area": 274200, "population": 24601700},
    {"country": "Новая Зеландия", "continent": "Австралия ва Океания", "area": 268680, "population": 5200000},
    {"country": "Габон", "continent": "Африка", "area": 267667, "population": 2400000},
    {"country": "Гвинея", "continent": "Африка", "area": 245857, "population": 15441993},
    {"country": "Великобритания", "continent": "Аврупо", "area": 244820, "population": 69931528},
    {"country": "Гана", "continent": "Африка", "area": 238540, "population": 35697557},
    {"country": "Румыния", "continent": "Аврупо", "area": 237500, "population": 18800605},
    {"country": "Лаос", "continent": "Осиё", "area": 236800, "population": 7974017},
    {"country": "Уганда", "continent": "Африка", "area": 236040, "population": 52761469},
    {"country": "Гайана", "continent": "Амрикои Ҷанубӣ", "area": 214970, "population": 800000},
    {"country": "Беларусь", "continent": "Аврупо", "area": 207628, "population": 8937018},
    {"country": "Кыргызстан", "continent": "Осиё", "area": 199951, "population": 7000000},
    {"country": "Сенегал", "continent": "Африка", "area": 196190, "population": 19366548},
    {"country": "Сирия", "continent": "Осиё", "area": 185180, "population": 26472497},
    {"country": "Камбоджа", "continent": "Осиё", "area": 181040, "population": 18051219},
    {"country": "Уругвай", "continent": "Амрикои Ҷанубӣ", "area": 176220, "population": 3400000},
    {"country": "Суринам", "continent": "Амрикои Ҷанубӣ", "area": 163820, "population": 600000},
    {"country": "Тунис", "continent": "Африка", "area": 163610, "population": 12415138},
    {"country": "Непал", "continent": "Осиё", "area": 147516, "population": 29629410},
    {"country": "Бангладеш", "continent": "Осиё", "area": 144000, "population": 177818044},
    {"country": "Таджикистан", "continent": "Осиё", "area": 143100, "population": 10978599},
    {"country": "Греция", "continent": "Аврупо", "area": 131940, "population": 9897115},
    {"country": "Никарагуа", "continent": "Амрикои Шимолӣ", "area": 129494, "population": 7000000},
    {"country": "Эритрея", "continent": "Африка", "area": 121320, "population": 3500000},
    {"country": "Северная Корея", "continent": "Осиё", "area": 120540, "population": 26633691},
    {"country": "Малави", "continent": "Африка", "area": 118480, "population": 22785535},
    {"country": "Бенин", "continent": "Африка", "area": 112620, "population": 15170419},
    {"country": "Гондурас", "continent": "Амрикои Шимолӣ", "area": 112090, "population": 11184760},
    {"country": "Либерия", "continent": "Африка", "area": 111370, "population": 5500000},
    {"country": "Болгария", "continent": "Аврупо", "area": 110910, "population": 6500000},
    {"country": "Куба", "continent": "Амрикои Шимолӣ", "area": 110860, "population": 10892659},
    {"country": "Гватемала", "continent": "Амрикои Шимолӣ", "area": 108890, "population": 18967978},
    {"country": "Исландия", "continent": "Аврупо", "area": 103000, "population": 380000},
    {"country": "Южная Корея", "continent": "Осиё", "area": 100210, "population": 51600388},
    {"country": "Венгрия", "continent": "Аврупо", "area": 93030, "population": 9585818},
    {"country": "Португалия", "continent": "Аврупо", "area": 92082, "population": 10395362},
    {"country": "Иордания", "continent": "Осиё", "area": 89400, "population": 11589532},
    {"country": "Сербия", "continent": "Аврупо", "area": 88361, "population": 7000000},
    {"country": "Азербайджан", "continent": "Осиё ва Аврупо", "area": 86600, "population": 10454855},
    {"country": "Австрия", "continent": "Аврупо", "area": 83858, "population": 9107266},
    {"country": "ОАЭ", "continent": "Осиё", "area": 82880, "population": 11574682},
    {"country": "Чехия", "continent": "Аврупо", "area": 78866, "population": 10527781},
    {"country": "Панама", "continent": "Амрикои Шимолӣ", "area": 78200, "population": 4500000},
    {"country": "Сьерра-Леоне", "continent": "Африка", "area": 71740, "population": 8996745},
    {"country": "Ирландия", "continent": "Аврупо", "area": 70273, "population": 5200000},
    {"country": "Грузия", "continent": "Осиё ва Аврупо", "area": 69700, "population": 4000000},
    {"country": "Шри-Ланка", "continent": "Осиё", "area": 65610, "population": 23348315},
    {"country": "Литва", "continent": "Аврупо", "area": 65300, "population": 2800000},
    {"country": "Латвия", "continent": "Аврупо", "area": 64589, "population": 1900000},
    {"country": "Того", "continent": "Африка", "area": 56785, "population": 9930918},
    {"country": "Хорватия", "continent": "Аврупо", "area": 56542, "population": 4000000},
    {"country": "Босния и Герцеговина", "continent": "Аврупо", "area": 51129, "population": 3300000},
    {"country": "Коста-Рика", "continent": "Амрикои Шимолӣ", "area": 51100, "population": 5200000},
    {"country": "Словакия", "continent": "Аврупо", "area": 48845, "population": 5500000},
    {"country": "Доминиканская Республика", "continent": "Амрикои Шимолӣ", "area": 48730, "population": 11609500},
    {"country": "Эстония", "continent": "Аврупо", "area": 45226, "population": 1300000},
    {"country": "Дания", "continent": "Аврупо", "area": 43094, "population": 5900000},
    {"country": "Нидерланды", "continent": "Аврупо", "area": 41526, "population": 18448775},
    {"country": "Швейцария", "continent": "Аврупо", "area": 41290, "population": 9007798},
    {"country": "Бутан", "continent": "Осиё", "area": 38394, "population": 800000},
    {"country": "Гвинея-Бисау", "continent": "Африка", "area": 36120, "population": 2000000},
    {"country": "Молдова", "continent": "Аврупо", "area": 33843, "population": 2500000},
    {"country": "Бельгия", "continent": "Аврупо", "area": 30528, "population": 11774642},
    {"country": "Лесото", "continent": "Африка", "area": 30355, "population": 2300000},
    {"country": "Армения", "continent": "Осиё", "area": 29743, "population": 3000000},
    {"country": "Албания", "continent": "Аврупо", "area": 28748, "population": 2800000},
    {"country": "Соломоновы Острова", "continent": "Австралия ва Океания", "area": 28896, "population": 800000},
    {"country": "Экваториальная Гвинея", "continent": "Африка", "area": 28051, "population": 1700000},
    {"country": "Бурунди", "continent": "Африка", "area": 27830, "population": 14729157},
    {"country": "Гаити", "continent": "Амрикои Шимолӣ", "area": 27750, "population": 12037506},
    {"country": "Руанда", "continent": "Африка", "area": 26338, "population": 14889693},
    {"country": "Северная Македония", "continent": "Аврупо", "area": 25713, "population": 2100000},
    {"country": "Джибути", "continent": "Африка", "area": 23200, "population": 1100000},
    {"country": "Ватикан", "continent": "Аврупо", "area": 0.44, "population": 842},
    {"country": "Монако", "continent": "Аврупо", "area": 2.02, "population": 39242},
    {"country": "Науру", "continent": "Австралия ва Океания", "area": 21, "population": 12700},
    {"country": "Тувалу", "continent": "Австралия ва Океания", "area": 26, "population": 12000},
    {"country": "Палау", "continent": "Австралия ва Океания", "area": 459, "population": 18000},
    {"country": "Сан-Марино", "continent": "Аврупо", "area": 61, "population": 34000},
    {"country": "Лихтенштейн", "continent": "Аврупо", "area": 160, "population": 39000},
    {"country": "Сейшельские Острова", "continent": "Африка", "area": 459, "population": 100000},
    {"country": "Мальдивы", "continent": "Осиё", "area": 298, "population": 528000},
    {"country": "Мальта", "continent": "Аврупо", "area": 316, "population": 563000},
    {"country": "Сингапур", "continent": "Осиё", "area": 728, "population": 6000000},
    {"country": "Бахрейн", "continent": "Осиё", "area": 778, "population": 1500000},
    {"country": "Кирибати", "continent": "Австралия ва Океания", "area": 811, "population": 120000},
    {"country": "Сент-Винсент и Гренадины", "continent": "Амрикои Шимолӣ", "area": 389, "population": 110000}
]
state = {}
used_countries = {}

# ====================== START ======================
async def start(update: Update, context: CallbackContext) -> None:
    user_id = update.effective_user.id
    state[user_id] = {'playing': False, 'mode': None, 'level': None, 'errors': 0, 'correct': 0}
    
    keyboard = [[KeyboardButton("Ха"), KeyboardButton("Не")]]
    await update.message.reply_text(
        "Ассалом! Ман боти таълимӣ ҳастам 🌍\n"
        "Мехоҳӣ дониши географиатро санҷӣ?",
        reply_markup=ReplyKeyboardMarkup(keyboard, one_time_keyboard=True)
    )

async def choose_mode(update: Update, context: CallbackContext) -> None:
    keyboard = [
        [KeyboardButton("Пойтахтҳо"), KeyboardButton("Континентҳо")],
        [KeyboardButton("Масоҳат"), KeyboardButton("Аҳолӣ")]
    ]
    await update.message.reply_text(
        "🎯 Режимро интихоб кун:\n"
        "• Пойтахтҳо (Сабук / Миёна / Мушкил)\n"
        "• Континентҳо\n"
        "• Масоҳат (кадом калонтар)\n"
        "• Аҳолӣ (кадом зиёдтар)",
        reply_markup=ReplyKeyboardMarkup(keyboard, one_time_keyboard=True, resize_keyboard=True)
    )

async def choose_level(update: Update, context: CallbackContext) -> None:
    keyboard = [
        [KeyboardButton("Сабук")],
        [KeyboardButton("Миёна")],
        [KeyboardButton("Мушкил")]
    ]
    await update.message.reply_text(
        "Сатҳи мушкилиро интихоб кун:\n- Сабук\n- Миёна\n- Мушкил",
        reply_markup=ReplyKeyboardMarkup(keyboard, one_time_keyboard=True)
    )

# ====================== ГЕНЕРАЦИЯ САВОЛОВ ======================
async def generate_question(update: Update, context: CallbackContext) -> None:
    user_id = update.effective_user.id
    mode = state[user_id].get('mode')

    if mode == "Пойтахтҳо":
        await generate_capital_question(update, context)
    elif mode == "Континентҳо":
        await generate_continent_question(update, context)
    elif mode == "Масоҳат":
        await generate_area_question(update, context)
    elif mode == "Аҳолӣ":
        await generate_population_question(update, context)

async def generate_capital_question(update: Update, context: CallbackContext) -> None:
    user_id = update.effective_user.id
    level = state[user_id]['level']
    available = [c for c in countries.get(level, []) if c['country'] not in used_countries.get(user_id, [])]
    
    if not available:
        await update.message.reply_text("Ҳама саволҳо тамом шуданд!")
        await end_game(update, context)
        return
    
    q = random.choice(available)
    used_countries[user_id].append(q['country'])
    
    all_wrong = [c['capital'] for c in countries[level] if c['capital'] != q['capital']]
    wrongs = random.sample(all_wrong, 2)
    options = [q['capital']] + wrongs
    random.shuffle(options)
    
    correct_letter = chr(65 + options.index(q['capital']))
    state[user_id]['current_question'] = {'correct': correct_letter, 'mode': 'capital'}
    
    text = f"Пойтахти {q['country']} чист?\n"
    for i, opt in enumerate(options):
        text += f"{chr(65 + i)}: {opt}\n"
    
    keyboard = [[KeyboardButton("A"), KeyboardButton("B"), KeyboardButton("C")]]
    await update.message.reply_text(text, reply_markup=ReplyKeyboardMarkup(keyboard, one_time_keyboard=True))

async def generate_continent_question(update: Update, context: CallbackContext) -> None:
    user_id = update.effective_user.id
    country = random.choice(data)
    correct = country["continent"]
    options = [correct, "Африка", "Аврупо", "Осиё", "Амрикои Шимолӣ", "Амрикои Ҷанубӣ", "Австралия ва Океания"]
    random.shuffle(options)
    options = options[:3]
    correct_letter = chr(65 + options.index(correct))
    
    state[user_id]['current_question'] = {'correct': correct_letter, 'mode': 'continent'}
    
    text = f"{country['country']} дар кадом қитъа ҷойгир аст?\n"
    for i, opt in enumerate(options):
        text += f"{chr(65 + i)}: {opt}\n"
    
    keyboard = [[KeyboardButton("A"), KeyboardButton("B"), KeyboardButton("C")]]
    await update.message.reply_text(text, reply_markup=ReplyKeyboardMarkup(keyboard, one_time_keyboard=True))

async def generate_area_question(update: Update, context: CallbackContext) -> None:
    user_id = update.effective_user.id
    c1, c2 = random.sample(data, 2)
    bigger = "1" if c1["area"] > c2["area"] else "2"
    
    state[user_id]['current_question'] = {'correct': bigger, 'mode': 'area'}
    
    text = (
        f"Кадом кишвар аз рӯи масоҳат калонтар аст?\n\n"
        f"1️⃣ {c1['country']}\n\n"
        f"2️⃣ {c2['country']}"
    )
    
    keyboard = [
        [KeyboardButton("1")],
        [KeyboardButton("2")]
    ]
    
    await update.message.reply_text(
        text, 
        reply_markup=ReplyKeyboardMarkup(keyboard, one_time_keyboard=True, resize_keyboard=True)
    )
async def generate_area_question(update: Update, context: CallbackContext) -> None:
    """Вопрос: Какая страна больше по площади"""
    user_id = update.effective_user.id
    c1, c2 = random.sample(data, 2)
    bigger = "1" if c1["area"] > c2["area"] else "2"
    
    state[user_id]['current_question'] = {'correct': bigger, 'mode': 'area'}
    
    text = f"Кадом кишвар аз рӯи масоҳат калонтар аст?\n\n1️⃣ {c1['country']}\n\n2️⃣ {c2['country']}"
    
    keyboard = [[KeyboardButton("1")], [KeyboardButton("2")]]
    
    await update.message.reply_text(
        text, 
        reply_markup=ReplyKeyboardMarkup(keyboard, one_time_keyboard=True, resize_keyboard=True)
    )
async def generate_population_question(update: Update, context: CallbackContext) -> None:
    """Вопрос: Какая страна больше по населению"""
    user_id = update.effective_user.id
    c1, c2 = random.sample(data, 2)
    bigger = "1" if c1["population"] > c2["population"] else "2"
    
    state[user_id]['current_question'] = {'correct': bigger, 'mode': 'population'}
    
    text = f"Дар кадом кишвар аҳолӣ зиёдтар аст?\n\n1️⃣ {c1['country']}\n\n2️⃣ {c2['country']}"
    
    keyboard = [[KeyboardButton("1")], [KeyboardButton("2")]]
    
    await update.message.reply_text(
        text, 
        reply_markup=ReplyKeyboardMarkup(keyboard, one_time_keyboard=True, resize_keyboard=True)
    )

# ====================== HANDLE MESSAGE ======================
async def handle_message(update: Update, context: CallbackContext) -> None:
    user_id = update.effective_user.id
    text = update.message.text.strip()

    if user_id not in state:
        await start(update, context)
        return

    if not state[user_id]['playing']:
        if text == "Ха":
            state[user_id]['correct'] = 0
            state[user_id]['errors'] = 0
            state[user_id]['playing'] = True
            await choose_mode(update, context)
        elif text == "Не":
            await update.message.reply_text("Хуб, агар хоҳиш кардӣ — /start пахш кун!")
        return

    # Выбор режима
    if state[user_id].get('mode') is None:
        if text in ["Пойтахтҳо", "Континентҳо", "Масоҳат", "Аҳолӣ"]:
            state[user_id]['mode'] = text
            if text == "Пойтахтҳо":
                await choose_level(update, context)
            else:
                await update.message.reply_text(f"✅ Режими **{text}** оғоз шуд!")
                await generate_question(update, context)
            return

    # Выбор уровня для Пойтахтҳо
    if state[user_id].get('mode') == "Пойтахтҳо" and state[user_id].get('level') is None:
        level_map = {"Сабук": "Сабук", "Миёна": "Миёна", "Мушкил": "Мушкил"}
        if text in level_map:
            state[user_id]['level'] = level_map[text]
            used_countries[user_id] = []
            await update.message.reply_text(f"Сатҳи **{text}** интихоб шуд! Сар мекунем...")
            await generate_question(update, context)
        return

    # Проверка ответа
    if 'current_question' in state[user_id]:
        correct = state[user_id]['current_question']['correct']
        mode_type = state[user_id]['current_question'].get('mode', '')

        user_answer = text.upper() if mode_type in ['capital', 'continent'] else text

        if user_answer == correct:
            state[user_id]['correct'] += 1
            await update.message.reply_text("🎉 Табрик! Дуруст!")
        else:
            state[user_id]['errors'] += 1
            await update.message.reply_text(f"❌ Нодуруст. {3 - state[user_id]['errors']} имконият мондааст.")

        if state[user_id]['errors'] >= 3:
            await end_game(update, context)
            return

        del state[user_id]['current_question']
        await generate_question(update, context)

# ====================== END GAME ======================
async def end_game(update: Update, context: CallbackContext) -> None:
    user_id = update.effective_user.id
    correct = state[user_id]['correct']
    total = correct + state[user_id]['errors']
    level_text = "Ибтидоӣ" if correct < 10 else "Миёна" if correct < 50 else "Профессионал"
    
    keyboard = [[KeyboardButton("Ха"), KeyboardButton("Не")]]
    await update.message.reply_text(
        f"🏁 Бозӣ ба охир расид!\n"
        f"Ту {correct} аз {total} дуруст ҷавоб додӣ.\n"
        f"Сатҳи дониш: {level_text}\n\n"
        "Боз мехоҳӣ бозӣ кунӣ?",
        reply_markup=ReplyKeyboardMarkup(keyboard, one_time_keyboard=True)
    )
    state[user_id]['playing'] = False
    state[user_id]['mode'] = None
    state[user_id]['level'] = None
    if user_id in used_countries:
        del used_countries[user_id]

async def error_handler(update: Update, context: CallbackContext) -> None:
    logging.error(f"Хатогӣ: {context.error}")
    if update and update.message:
        await update.message.reply_text("Хатогӣ. /start пахш кунед.")

def main() -> None:
    logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
    application = Application.builder().token(TOKEN).build()
    application.add_handler(CommandHandler("start", start))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    application.add_error_handler(error_handler)
    application.run_polling()

if __name__ == '__main__':
    main()