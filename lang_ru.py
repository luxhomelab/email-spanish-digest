"""Russian copy of the site: everything a reader of /ru/ sees that is not in
templates/ru/, templates/calc-copy/ru/, static/js/*-ru.js or the data/
translations. The registry entry in build.py (LANGS) points here.

Style and terms: .claude/ru-style-guide.md.
  * STRINGS: the English text is the key; every {placeholder}, HTML tag and
    leading or trailing space stay as they are.
  * Counted text is {"one": "{n} новость", "few": "{n} новости", "many":
    "{n} новостей"}, picked by plural(n): 1, 21 / 2-4, 22 / 5-20, 25.
"""

import re

# Genitive, as in "22 декабря 2026 года"; short, as in "22 дек. 2026".
MONTHS = ["января", "февраля", "марта", "апреля", "мая", "июня", "июля",
          "августа", "сентября", "октября", "ноября", "декабря"]
MONTHS_SHORT = ["янв.", "февр.", "марта", "апр.", "мая", "июня", "июля",
                "авг.", "сент.", "окт.", "нояб.", "дек."]


def plural(n):
    """Plural form of a STRINGS dict for the number n: "one", "few" or "many"."""
    if not isinstance(n, int):
        return "many"
    n = abs(n)
    if n % 10 == 1 and n % 100 != 11:
        return "one"
    if n % 10 in (2, 3, 4) and n % 100 not in (12, 13, 14):
        return "few"
    return "many"


# --- Keywords -----------------------------------------------------------------
# story_keywords of data/articles_ru/*.md link a story to a guide. Russian
# inflects, so a keyword matches in every case and number: write it once, in
# the nominative ("ипотека" also finds "ипотеку", "ипотечный" needs its own).
_WORD = re.compile(r"[а-яё]+|[^а-яё]+", re.I)
_ADJ = re.compile(r"(?:[ыо]й|ая|яя|ое|ее|ые|(?<=[кгхшщчжн])ий|(?<=[кгхшщчж])ие)$")
_ADJ_ENDINGS = "(?:[ыио]й|ая|яя|[ое][ейм]|[ыи]е|[ое]го|[ое]му|[ыи]ми?|[ыи]х|ую|юю|[ое]ю)"
_NOUN_ENDINGS = "(?:[аяоеыиуюьй]|[ое]й|[ое]м|[ое]в|[ая]ми?|[ая]х|ью)?"
_IY_ENDINGS = "и(?:[йяеюи]|ем|ей|ями?|ях)"  # -ия, -ие, -ий: "декларация", "повышение"


def _stem_pattern(word):
    """Regex of one lower-case Russian word in all its forms."""
    if len(word) > 5 and _ADJ.search(word):
        return _ADJ.sub("", word) + _ADJ_ENDINGS
    if len(word) > 4 and re.search(r"и[яейи]$", word):
        return word[:-2] + _IY_ENDINGS
    if re.search(r"[^аеиоуыэюя]ка$", word):  # покупка - покупок, новостройка - новостроек
        return f"(?:{word[:-1]}{_NOUN_ENDINGS}|{re.sub('й$', '', word[:-2])}[ое]к)"
    stem = re.sub(r"[аяоеыиуюьй]$", "", word)
    if len(stem) < 3:
        return word
    # A vowel that comes and goes: рынок - рынка, иностранец - иностранца.
    return re.sub(r"(?<=..[^аеиоуыэюя])[ое]([кц])$", r"[ое]?\1", stem) + _NOUN_ENDINGS


def keyword_pattern(keyword):
    """Regex source matching a story keyword in every case and number, with е
    and ё alike. Latin words, numbers and abbreviations in capitals (ВНЖ, НДС)
    match exactly."""
    out = ""
    for part in _WORD.findall(keyword):
        if not re.match(r"[а-яё]", part, re.I) or (part.isupper() and len(part) > 1):
            out += re.escape(part)
        else:
            stem = _stem_pattern(part.lower().replace("ё", "е"))
            out += re.sub(r"\[[^\]]*\]|е", lambda m: m[0].replace("е", "её") if m[0] != "е" else "[её]", stem)
    return out


# --- UI strings: the English text is the key ----------------------------------
STRINGS = {
    # Brand / breadcrumbs / navigation
    "Home": "Главная",
    "Archive": "Архив",
    # 404 page (swapped in by its script under /<lang>/)
    "Page not found — Spanified": "Страница не найдена — Spanified",
    "Not found": "Не найдено",
    "Lost in Spain?": "Заблудились в Испании?",
    "This page doesn't exist (anymore).": "Такой страницы нет (или больше нет).",
    "Here's the way back": "Как вернуться",
    "Today's digest": "Свежий выпуск",
    "Page {n}": "Страница {n}",
    "Spain Daily Digest": "Испания за день",
    # Category display names (slug.capitalize() is the key)
    "Property": "Недвижимость",
    "Housing": "Жильё",
    "Economy": "Экономика",
    "Politics": "Политика",
    "Work": "Работа",
    "Visa": "Визы",
    "Health": "Медицина",
    "Migration": "Миграция",
    "Taxes": "Налоги",
    "Events": "События",
    "Culture": "Культура",
    "Science & nature": "Наука и природа",
    "Around Spain": "По Испании",
    "regional": "регионы",
    "News": "Новости",
    # Digest meta (digest_meta_title / digest_meta_description)
    "Spain News in English": "Новости Испании на русском",
    "Spain News in English, {day}": "Новости Испании на русском, {day}",
    "Spain News {day}": "Новости Испании, {day}",
    "Spain News {day}, {year} | Spain Daily Digest": "Новости Испании, {day} {year} | Испания за день",
    "Spain news, {date}: {title}": "Новости Испании, {date}: {title}",
    "; plus {n} more stories": {"one": "; и ещё {n} новость", "few": "; и ещё {n} новости", "many": "; и ещё {n} новостей"},
    "Spain Daily Digest for {date} — the day's top news from Spain, summarized in English.": "Испания за день, выпуск {date}: главные новости Испании на русском.",
    # digest.html
    "Spain Daily Digest for {date} — the day's top stories from Spain, summarized in English.": "Испания за день, выпуск {date}: главное, что произошло в Испании за день, на русском.",
    "Spain Daily Digest:": "Испания за день:",
    "Edited by": "Редактор:",
    "{n} story": "{n} новость",
    "{n} stories": {"one": "{n} новость", "few": "{n} новости", "many": "{n} новостей"},
    "◆ IMPORTANT": "◆ ВАЖНО",
    "Explainer:": "Разбор:",
    "Calculator:": "Калькулятор:",
    "More news on this topic:": "Ещё по этой теме:",
    "Sunday shopping reminder": "Магазины в воскресенье",
    "Mercadona is closed tomorrow": "Завтра Mercadona закрыта",
    "Most supermarkets in Spain shut on Sundays. If the fridge is looking empty, shop today.": "Большинство супермаркетов в Испании по воскресеньям не работают. Если в холодильнике пусто, сходите в магазин сегодня.",
    "Mercadona is closed today": "Сегодня Mercadona закрыта",
    "Corner shops, petrol-station stores and some city-centre supermarkets stay open.": "Открыты магазинчики у дома, магазины на заправках и некоторые супермаркеты в центре города.",
    "Enjoyed this digest? Share it with a friend.": "Понравился выпуск? Поделитесь им с друзьями.",
    "Tools and guides for today's news": "Калькуляторы и гайды к сегодняшним новостям",
    "This digest is based on real news, created with the help of AI and reviewed by a human.": "Выпуск основан на реальных новостях. Их отбирает и проверяет редактор, а готовить тексты и перевод помогает ИИ.",
    "More digests": "Другие выпуски",
    "Copied!": "Скопировано!",
    # Share (partials/share.html, attach_share)
    "Share:": "Поделиться:",
    "Share on {network}": "Поделиться в {network}",
    "Copy link": "Копировать ссылку",
    "Copy": "Копировать",
    "{headline} — Spain Daily Digest": "{headline} — Испания за день",
    "{title} — via Spanified": "{title} — Spanified",
    # Subscribe CTA card (partials/cta-form-card.html)
    "Free · Every morning · 5-minute read": "Бесплатно · Каждое утро · 5 минут",
    "Spain's top news, in English, every morning": "Главные новости Испании на русском каждое утро",
    "One short email a day — what happened in Spain and why it matters. Free, no spam, unsubscribe anytime.": "Одно короткое письмо в день: что произошло в Испании и почему это важно. Бесплатно, без спама, отписаться можно в любой момент.",
    "Join 1,000+ email subscribers · cancel anytime": "Бесплатно · отписка в любой момент",
    "Subscribe free": "Подписаться",
    # Hub cards (hub_card, partials/hub-cards.html)
    "Calculator": "Калькулятор",
    "Guide": "Гайд",
    "Net Salary Calculator": "Калькулятор зарплаты",
    "Your payslip after IRPF and Social Security, and the Renta refund.": "Сколько останется после IRPF и взносов и сколько вернут по Renta.",
    "Autónomo Tax Calculator": "Калькулятор налогов autónomo",
    "Social security quota and IRPF for the self-employed.": "Взнос в Seguridad Social и IRPF для самозанятых.",
    "Property Buying Cost Calculator": "Расходы при покупке жилья",
    "ITP, IVA/IGIC, AJD, notary and registry fees by region.": "ITP, IVA/IGIC, AJD, нотариус и реестр по регионам.",
    "Rental Yield Calculator": "Доходность аренды",
    "Net yield, cash flow and IRR with resident and non-resident taxes.": "Чистая доходность, денежный поток и IRR после налогов: для резидентов и нерезидентов.",
    "Electricity Bill Calculator": "Счёт за электричество",
    "PVPC and tariff comparison for your monthly bill.": "Ваш месячный счёт по PVPC и другим тарифам.",
    "A {n}-minute read": {"one": "{n} минута чтения", "few": "{n} минуты чтения", "many": "{n} минут чтения"},
    # archive.html
    "Spanish News in English: Daily Archive — Spain Daily": "Новости Испании на русском: архив выпусков — Испания за день",
    " — Page {n}": " — страница {n}",
    "Browse every Spain Daily edition: Spanish news in English, summarized each day from the Spanish press.": "Все выпуски «Испании за день»: новости из испанской прессы, каждый день на русском.",
    " Page {n}.": " Страница {n}.",
    "Spain Daily archive": "Архив «Испании за день»",
    " — page {n}": " — страница {n}",
    "Every edition of the Spain Daily digest.": "Все выпуски «Испании за день».",
    "Latest": "Свежий",
    "{n} news": {"one": "{n} новость", "few": "{n} новости", "many": "{n} новостей"},
    "No digests yet. Check back soon.": "Выпусков пока нет. Загляните позже.",
    "« First": "« В начало",
    "← Prev": "← Назад",
    "Next →": "Вперёд →",
    # category.html
    "{name} News in Spain, in English — Spanified": "{name}: новости Испании на русском — Spanified",
    "{name} news in Spain": "Новости Испании: {name}",
    "{n} news · newest first · updated every morning": {"one": "{n} новость · сначала свежие · обновляется каждое утро", "few": "{n} новости · сначала свежие · обновляется каждое утро", "many": "{n} новостей · сначала свежие · обновляется каждое утро"},
    "Get {name} news in your inbox every morning →": "Новости на тему «{name}» каждое утро на почту →",
    "{name} in Spain: calculators and guides": "{name}: калькуляторы и гайды по Испании",
    "→ Read the full digest": "→ Читать весь выпуск",
    # Articles (article.html, articles.html, article_toc_html, load_articles)
    "Articles": "Статьи",
    "Articles — Spanified": "Статьи о жизни в Испании: налоги, жильё, документы",
    "Spanified articles — practical guides to living in Spain: electricity, taxes, visas, property and everyday life.": "Практичные статьи о жизни в Испании: электричество, налоги, визы, покупка жилья и повседневные дела. Понятно, конкретно и по делу.",
    "Spanified articles": "Статьи о жизни в Испании",
    "Practical guides to living in Spain — learned by doing.": "Практические гайды о жизни в Испании: всё проверено на себе.",
    "No articles yet. Check back soon.": "Статей пока нет. Загляните позже.",
    "{n} min read": {"one": "{n} мин чтения", "few": "{n} мин чтения", "many": "{n} мин чтения"},
    "By": "Автор:",
    "Dmytro Shvechikov": "Дмитрий Швечиков",
    "Founder and Editor": "Основатель и редактор",
    "In this guide": "Содержание",
    "Frequently asked questions": "Частые вопросы",
    "Key takeaway": "Главное",
    "Good to know": "Полезно знать",
    "Related calculators and guides": "Калькуляторы и гайды по теме",
    "Found this useful? Share it with a friend.": "Пригодилось? Поделитесь с друзьями.",
    "Written from first-hand experience in Spain and reviewed by a human.": "Написано по личному опыту жизни в Испании и проверено человеком.",
    # Home page (index.html). Adapt for the Russian edition: the digest
    # is in Russian, so "in English" claims do not carry over.
    "Spain Daily: Spanish News in English | Spanified": "Новости Испании на русском: Испания за день | Spanified",
    "Spanish news in English, every morning: Spain Daily sums up Spain's top stories on rents, taxes, visas and jobs. Read online or by email. Free.": "Главные новости Испании на русском каждое утро: аренда, налоги, ВНЖ и работа. Читайте на сайте или получайте бесплатную рассылку на почту.",
    "Spain Daily": "Испания за день",
    "Spanified Spain Daily": "Spanified: Испания за день",
    "Spain Daily newsletter": "Рассылка «Испания за день»",
    "Spanified: Spain Daily, a free morning newsletter with Spain's top news in plain English, plus calculators, quizzes and guides for life in Spain.": "Spanified: «Испания за день», бесплатная утренняя рассылка с главными новостями Испании простым языком, а ещё калькуляторы, тесты и гайды о жизни в Испании.",
    "Free daily newsletter with Spain's top news in plain English, a 5-minute read.": "Бесплатная ежедневная рассылка с главными новостями Испании простым языком, 5 минут на чтение.",
    "Spain Daily digest": "Испания за день",
    "Spanish news in English: Spain Daily, every morning": "Новости Испании на русском: каждое утро",
    "Spain Daily by": "«Испания за день» от",
    " is a daily digest of Spanish newspapers in English: your 5-minute catch-up on what's happening in Spain.": " — это ежедневная сводка испанских газет на русском: за 5 минут вы узнаёте, что происходит в Испании.",
    "Get Spain Daily by email": "Получать на почту",
    "Read today's edition": "Читать сегодняшний выпуск",
    "Free. One email around 08:00 Madrid time, seven days a week. Join 1,000+ email subscribers, cancel anytime.": "Бесплатно. Одно письмо около 08:00 по Мадриду, семь дней в неделю. Отписаться можно в любой момент.",
    "Read the full edition: {date}": "Читать весь выпуск: {date}",
    "Browse past editions": "Прошлые выпуски",
    "How Spain Daily works": "Как устроена «Испания за день»",
    "Spanish news sources": "испанских источников",
    "El País, El Mundo and 9 more": "El País, El Mundo и ещё 9",
    "email in English": "письмо на русском",
    "Around 08:00 Madrid time, every day": "Каждый день около 08:00 по Мадриду",
    "minutes to read": "минут на чтение",
    "And you're up to speed on Spain": "и вы в курсе испанских дел",
    "About Spain Daily": "О проекте «Испания за день»",
    "What is Spain Daily?": "Что такое «Испания за день»?",
    "Spain moves fast. Every morning we read the Spanish press cover to cover and hand you only the news that affects your life.": "В Испании всё быстро меняется. Каждое утро мы читаем испанскую прессу от корки до корки и оставляем только те новости, которые касаются вашей жизни.",
    "What you get": "Что вы получаете",
    "A daily Spain news digest: short summaries in plain English, zero clickbait.": "Ежедневную сводку новостей Испании: короткие пересказы простым языком, без кликбейта.",
    "What it covers": "О чём пишем",
    "Rents, taxes, visas, jobs and the other stories that change daily life here.": "Аренда, налоги, визы, работа и другие темы, которые меняют повседневную жизнь здесь.",
    "Who it's for": "Для кого",
    "People who live in Spain, are planning the move or are watching from afar.": "Для тех, кто живёт в Испании, собирается переехать или следит за страной издалека.",
    "Spanish newspapers in English: what we read": "Испанские газеты на русском: что мы читаем",
    "Spain Daily is a newsletter, not a newspaper. We do not report the news ourselves: every day we aggregate the Spanish press, translate and summarize the stories in English, and link each one to its source.": "«Испания за день» — это рассылка, а не газета. Своих репортажей мы не пишем: каждый день читаем испанскую прессу, переводим и пересказываем новости на русском и к каждой даём ссылку на источник.",
    "Sources": "Источники",
    "agency": "агентство",
    "International news makes the cut only when it directly affects Spain. It is": "Международные новости попадают в выпуск, только если прямо касаются Испании. Это",
    "Spanish news in English": "новости Испании на русском",
    ", built for the English-language reader who wants the Spanish press without reading it in Spanish.": ": для тех, кому интересна испанская пресса, но не хочется читать её по-испански.",
    "How Spain Daily is made": "Как готовится «Испания за день»",
    "How it works": "Как это работает",
    "We aggregate the Spanish press": "Собираем испанскую прессу",
    "National dailies, wires and regional titles. We pick what affects your life: rents, taxes, visas, jobs.": "Национальные газеты, агентства и региональные издания. Выбираем то, что касается вашей жизни: аренда, налоги, визы, работа.",
    "We summarize in plain English": "Пересказываем простым языком",
    "Short factual briefs with links to the sources, AI-assisted and checked by": "Коротко, по фактам и со ссылками на источники. ИИ помогает писать пересказы и переводит их на русский, а пересказы проверяет",
    "the editor": "редактор",
    " before every send.": " перед каждой отправкой.",
    "You read it in 5 minutes": "Вы читаете выпуск за 5 минут",
    "In your inbox around 08:00 Madrid time, seven days a week.": "Письмо приходит около 08:00 по Мадриду, семь дней в неделю.",
    "Who makes the digest": "Кто делает выпуски",
    "Founder and editor, based in Spain": "Основатель и редактор, живёт в Испании",
    "Dmytro shapes each edition himself: he checks every AI-written summary against the original reporting and cuts anything that falls short.": "Дмитрий сам собирает каждый выпуск: сверяет пересказы ИИ с оригинальными публикациями и убирает всё, что не дотягивает. На русский выпуск переводит ИИ.",
    "Meet the editor": "О редакторе",
    "editions": {"one": "выпуск", "few": "выпуска", "many": "выпусков"},
    "since {date}": "с {date}",
    "followers on Threads and Reddit, all languages combined": "подписаны на нас в Threads и Reddit, на всех языках вместе",
    "News by topic": "Новости по темам",
    "Latest news by topic": "Свежие новости по темам",
    "Interactive tools and quizzes": "Калькуляторы и тесты",
    "More from Spanified": "Ещё на Spanified",
    "Practical calculators, quick quizzes and guides for life in Spain. Free, no sign-up.": "Практичные калькуляторы, короткие тесты и гайды о жизни в Испании. Бесплатно и без регистрации.",
    "Calculators for life in Spain": "Калькуляторы для жизни в Испании",
    "Taxes, property and bills worked out in plain English.": "Налоги, жильё и счета: считаем и объясняем простыми словами.",
    "Open calculator": "Открыть калькулятор",
    "Quizzes, two minutes each": "Тесты на две минуты",
    "{title} quiz cover": "{title} — обложка теста",
    "Take the quiz": "Пройти тест",
    "Latest articles": "Новые статьи",
    "Practical guides to living in Spain — learned by doing, written in plain English.": "Практические гайды о жизни в Испании: всё проверено на себе и написано простым языком.",
    "Read the article": "Читать статью",
    "All articles": "Все статьи",
    "Questions": "Вопросы",
    "Questions, answered": "Вопросы и ответы",
    "The short version of what readers ask us most. Anything else?": "Коротко о том, что нас чаще всего спрашивают. Остались вопросы?",
    "Write to us": "Напишите нам",
    "Subscribe": "Подписаться",
    "Start tomorrow morning with Spain Daily": "Начните завтрашнее утро с «Испанией за день»",
    "Join 1,000+ email subscribers. Free, one email a day, cancel anytime.": "Бесплатно, одно письмо в день, отписаться можно в любой момент.",

    # Latest-edition preview on /ru/subscribe
    # (partials/latest-edition-preview.html).
    "The latest edition, as it arrived in readers' inboxes": "Так выглядит последний выпуск",
    "And {n} more stories.": {"one": "И ещё {n} новость.", "few": "И ещё {n} новости.", "many": "И ещё {n} новостей."},
    "Read this edition in full": "Читать выпуск целиком",

    # Site header (partials/header.html)
    "Spanified home": "Spanified: на главную",
    "Spain news in plain English": "Новости Испании простым языком",
    "Show menu": "Открыть меню",
    "Hide menu": "Закрыть меню",
    "Calculators": "Калькуляторы",
    "Quizzes": "Тесты",
    "Real or AI? — Spain news": "Правда или ИИ? Новости Испании",
    "Real Law or Myth? — Spanish law": "Закон или выдумка? Законы Испании",
    "About": "О проекте",
    "Contact": "Контакты",

    # Shared partials: breadcrumbs, language switcher, feed link, subscribe form, cookie banner.
    "Breadcrumb": "Навигационная цепочка",
    "Editor": "Редактор",
    "Confirm": "Подтверждение",
    "Success": "Подписка оформлена",
    "Unsubscribe": "Отписаться",
    "Language": "Язык",
    "Email address": "Электронная почта",
    "you@example.com": "you@example.com",
    "I agree to receive Spain Daily and accept the <a href=\"{privacy}\">data privacy statement</a> and <a href=\"{terms}\">Terms of Use</a>.": "Я хочу получать рассылку «Испания за день» и принимаю <a href=\"{privacy}\">политику конфиденциальности</a> и <a href=\"{terms}\">условия использования</a>.",
    "Leave this field empty": "Не заполняйте это поле",
    "Cookie choice": "Настройка cookie",
    "We’d like to use cookies for analytics and ad measurement, ours and our partners’.": "Мы хотели бы использовать cookie, свои и партнёрские, для аналитики и оценки рекламы.",
    "Cookie policy": "Политика cookie",
    "<strong>Necessary</strong> — always on: calculator and quiz state, your cookie choice, bot check on forms.": "<strong>Необходимые</strong> — всегда включены: состояние калькуляторов и тестов, ваш выбор cookie, защита форм от ботов.",
    "<strong>Analytics</strong> — Google Analytics counts visits and popular pages.": "<strong>Аналитика</strong> — Google Analytics считает посещения и популярные страницы.",
    "<strong>Marketing</strong> — Meta Pixel measures sign-ups from our Facebook and Instagram ads.": "<strong>Маркетинг</strong> — Meta Pixel оценивает подписки по нашей рекламе в Facebook и Instagram.",
    "Reject": "Отклонить",
    "Accept": "Принять",
    "Settings": "Настроить",
    "Save choices": "Сохранить",

    # OG image cards (og_images.py).
    "SPAIN DAILY": "ИСПАНИЯ ЗА ДЕНЬ",
    "GUIDE": "ГАЙД",
    "CALCULATOR": "КАЛЬКУЛЯТОР",
    "5-minute read": "5 минут чтения",
    "{n}-minute read": {"one": "{n} минута чтения", "few": "{n} минуты чтения", "many": "{n} минут чтения"},
    "Every morning": "Каждое утро",
    "Spain's top news, in English.": "Главные новости Испании на русском.",

    # --- Quizzes ---
    # Home page quiz block
    "Real stories from Spain, mixed with inventions. Can you tell which is which?": "Настоящие истории из Испании вперемешку с выдумками. Отличите одно от другого?",
    "Take the quiz: {title}": "{title} — пройти тест",
    # Quiz pages (quiz.html, quiz-result.html, quiz-success.html, quiz-subscribed.html)
    "Quiz": "Тест",
    "Spanified quiz": "Тест Spanified",
    "Some of these really happened in Spain. The rest we made up. Can you guess which is which?": "Кое-что из этого действительно случилось в Испании. Остальное мы придумали. Угадаете, что есть что?",
    "Try the first one. Real or fake?": "Начните с первого. Правда или фейк?",
    "Start the quiz": "Начать тест",
    "2 minutes · 10 questions · no email needed to play": "2 минуты · 10 вопросов · email для игры не нужен",
    "Your answers": "Ваши ответы",
    "Your persona is sealed": "Ваш типаж пока скрыт",
    "Open it with your email": "Чтобы открыть его, укажите email",
    "Confirm the link we send you and your persona opens right away. You also get Spain's top news in English every morning, free.": "Перейдите по ссылке из нашего письма, и ваш типаж сразу откроется. А ещё вы будете каждое утро бесплатно получать главные новости Испании на русском.",
    "Reveal my persona": "Узнать мой типаж",
    "{n} daily editions · free · unsubscribe anytime": {"one": "{n} ежедневный выпуск · бесплатно · отписка в любой момент", "few": "{n} ежедневных выпуска · бесплатно · отписка в любой момент", "many": "{n} ежедневных выпусков · бесплатно · отписка в любой момент"},
    "No thanks, just show my result": "Нет, спасибо, только результат",
    "Your persona": "Ваш типаж",
    "Think a friend would score higher? Send it.": "Думаете, друг наберёт больше? Отправьте ему тест.",
    "Spain's news, in plain English": "Новости Испании простым языком",
    "One sharp email every morning. Free, unsubscribe anytime.": "Одно дельное письмо каждое утро. Бесплатно, отписаться можно в любой момент.",
    "↺ Retake the quiz": "↺ Пройти ещё раз",
    "Try the other quiz: {title}": "{title} — другой тест",
    "Try the other quiz": "Пройти другой тест",
    "Play now →": "Играть →",
    "Take the quiz yourself": "Пройдите тест сами",
    "Share your result": "Поделитесь результатом",
    "Your friend scored <strong>{score}/10</strong> — {title}": "Результат друга: <strong>{score}/10</strong> — {title}",
    "{result} — {quiz} — Spanified": "{result} — {quiz} — Spanified",
    "{result} — {quiz}": "{result} — {quiz}",
    "Can you beat {score}/10? Take the quiz": "Наберёте больше, чем {score}/10? Пройдите тест",
    "Subscribed — your quiz result — Spanified": "Подписка оформлена: ваш результат теста — Spanified",
    "You're subscribed — see your {title} quiz result.": "Вы подписаны. Ваш результат: {title}",
    "Email confirmed. Spain Daily arrives tomorrow morning.": "Email подтверждён. «Испания за день» придёт завтра утром.",
    "{title} quiz result": "{title} — ваш результат",
    "Can't wait until tomorrow?": "Не хотите ждать до завтра?",
    "Read the latest digest": "Читать свежий выпуск",
    "Your result is on another device": "Ваш результат на другом устройстве",
    "Your result lives on the device and browser where you took the quiz. Open this page from there, or retake the quiz here. It takes 2 minutes and needs no email.": "Результат хранится на том устройстве и в том браузере, где вы проходили тест. Откройте эту страницу там или пройдите тест заново здесь: это займёт 2 минуты, и email не понадобится.",
    "Retake the quiz": "Пройти тест заново",
    "Quiz signup received — Spanified": "Заявка на подписку получена — Spanified",
    "Quiz signup received. Confirm your email to reveal your result.": "Заявка на подписку получена. Подтвердите email, чтобы увидеть результат.",
    "Check your inbox": "Проверьте почту",
    "One click left": "Остался один клик",
    "You're subscribing to <strong>Spain Daily</strong> — one free email every morning. Click the confirmation link in your email — your quiz result will open right after.": "Вы подписываетесь на <strong>«Испанию за день»</strong> — одно бесплатное письмо каждое утро. Нажмите на ссылку подтверждения в письме, и сразу откроется результат теста.",
    "<strong>Open the email</strong> from Spain Daily (arrives within a minute)": "<strong>Откройте письмо</strong> от «Испании за день» (придёт в течение минуты)",
    "<strong>Click the confirmation link</strong> inside": "<strong>Нажмите на ссылку подтверждения</strong> внутри",
    "<strong>Your quiz result opens</strong> — persona, score breakdown and shareable badge": "<strong>Откроется результат теста</strong>: ваш типаж, разбор ответов и картинка, которой можно поделиться",
    "Until you click that link, you're <strong>not</strong> subscribed yet — your result stays locked.": "Пока вы не нажмёте на ссылку, вы <strong>не</strong> подписаны, а результат остаётся закрытым.",
    "Can't find the email?": "Не нашли письмо?",
    "Check your <strong>Spam</strong> and <strong>Promotions</strong> tabs — it often lands there.": "Проверьте папки <strong>«Спам»</strong> и <strong>«Промоакции»</strong> — письмо часто попадает туда.",
    "If you find it, mark it as <strong>not spam</strong> or move it to your inbox.": "Если найдёте, отметьте его как <strong>«Не спам»</strong> или переместите во входящие.",
    "Wrong address?": "Ошиблись в адресе?",
    "{title} — Spanified": "{title}",
    "{title} — 10 questions, 2 minutes, half of it really happened in Spain. Take the quiz:": "{title} — 10 вопросов, 2 минуты, и половина из этого — чистая правда. Пройдите тест:",

    # --- Calculators ---
    # Breadcrumbs of the amount pages
    "{amount} per month": "{amount} в месяц",
    "Take home {amount} a month": "{amount} на руки в месяц",
    # OG cards (CALCULATOR_OG and the amount pages)
    "IRPF, Social Security & Renta, by region": "IRPF, взносы и Renta по регионам",
    "Cuota, IRPF & take-home pay, by region": "Взнос, IRPF и сумма на руки по регионам",
    "ITP, IVA/IGIC & AJD, by region": "ITP, IVA/IGIC и AJD по регионам",
    "Net yield after costs & tax": "Чистая доходность после расходов и налогов",
    "PVPC vs fixed-price tariffs": "PVPC и фиксированные тарифы",
    "{net} net a year  •  {rate} effective rate": "{net} на руки в год  •  эффективная ставка {rate}",
    "Cuota {quota} a month  •  {rate} total burden": "Взнос {quota} в месяц  •  взносы и IRPF {rate}",
    "{gross} gross  •  {net} net yield": "{gross} до расходов  •  {net} чистыми",
    # Breadcrumbs and share texts (render_calculators)
    "Net Salary": "Зарплата на руки",
    "Autónomo Tax": "Налоги autónomo",
    "Property Buying Cost": "Расходы на покупку жилья",
    "Rental Yield": "Доходность аренды",
    "Electricity Bill": "Счёт за электричество",
    "Spain Net Salary Calculator — payslip, IRPF and Renta refund by region — Spanified": "Калькулятор зарплаты в Испании: брутто и на руки | Spanified",
    "Autónomo Tax Calculator — Spain self-employed taxes — Spanified": "Калькулятор налогов autónomo в Испании | Spanified",
    "Spain Property Buying Cost Calculator — ITP, IVA/IGIC & AJD by region — Spanified": "Расходы при покупке жилья в Испании: калькулятор | Spanified",
    "Spain Rental Yield Calculator — net yield after tax — Spanified": "Доходность аренды в Испании: калькулятор | Spanified",
    "Spain Electricity Bill Calculator — PVPC & Tariff Comparison — Spanified": "Электричество в Испании: калькулятор счёта и тарифы | Spanified",
    # Shared by the calculator templates
    "Frequently Asked Questions": "Частые вопросы",
    "More Spain calculators": "Другие калькуляторы по Испании",
    " — your payslip after IRPF and Social Security, the Renta refund and every region compared.": " — зарплата на руки после IRPF и взносов, возврат по Renta и сравнение всех регионов.",
    " — social security quota and IRPF if you are self-employed.": " — взнос в Seguridad Social и IRPF для самозанятых.",
    " — ITP, IVA/IGIC, AJD, notary and registry fees by region, before you buy.": " — ITP, IVA/IGIC, AJD, нотариус и реестр по регионам: посчитайте до покупки.",
    " — net yield, cash-on-cash and IRR of a Spanish rental, with resident and non-resident taxes.": " — чистая доходность, доходность вложенных денег и IRR после налогов, для резидентов и нерезидентов.",
    "Calculation Error:": "Ошибка расчёта:",
    "Please check your inputs or contact support if the problem persists.": "Проверьте введённые данные. Если ошибка повторится, напишите нам.",
    # calculator-electricity.html
    "Spain Electricity Bill Calculator": "Калькулятор счёта за электричество в Испании",
    "Monthly electricity bill + supplier comparison — contracted power, kWh, taxes and VAT, in English.": "Месячный счёт за электричество и сравнение поставщиков: подключённая мощность, кВт·ч, налоги и IVA.",
    "Consumption": "Потребление",
    "Billing period": "Расчётный период",
    "Length of the bill you are modelling. Most Spanish bills cover 30 days (some meters bill bimonthly — use 60 then).": "За сколько дней считать счёт. Обычно в Испании это 30 дней. Если счёт приходит раз в два месяца, укажите 60.",
    "days ·": "дни ·",
    "Contracted power": "Подключённая мощность",
    "Your contracted capacity in kW (potencia contratada). You pay the capacity charge for it every day — see the supplier cards for the €/kW/day rate. Typical flats: 3.45–5.75 kW.": "Ваша подключённая мощность в кВт (potencia contratada). Плата за мощность начисляется каждый день; ставка в €/кВт в день указана в карточках поставщиков. Обычно для квартиры: 3,45–5,75\u00a0кВт.",
    "Total kWh used during the billing period on a flat (fv) tariff. Check the number on your bill — it is the 'energía consumida' figure.": "Сколько всего кВт·ч ушло за расчётный период при едином тарифе. Число есть в счёте, в строке «energía consumida».",
    "kWh / period ·": "кВт·ч за период ·",
    "kW ·": "кВт ·",
    "kWh ·": "кВт·ч ·",
    "kWh": "кВт·ч",
    "Subtotal": "Подытог",
    "Total": "Итого",
    "Punta (peak)": "Punta (пик)",
    "kWh consumed during peak hours (typically weekdays 10:00–14:00 and 18:00–22:00). The most expensive period on time-of-use tariffs.": "кВт·ч, израсходованные в пиковые часы (обычно будни с 10:00 до 14:00 и с 18:00 до 22:00). Самый дорогой период в тарифах по часам.",
    "Llano (shoulder)": "Llano (полупик)",
    "kWh consumed during shoulder hours — usually early morning and midday, priced between punta and valle.": "кВт·ч, израсходованные в полупиковые часы: обычно ранним утром и в середине дня. Цена между punta и valle.",
    "Valle (off-peak)": "Valle (вне пика)",
    "kWh consumed during off-peak hours — nights and weekends. The cheapest period; shift laundry, dishwasher and EV charging here.": "кВт·ч, израсходованные вне пика: ночью и в выходные. Это самые дешёвые часы, на них стоит перенести стирку, посудомойку и зарядку электромобиля.",
    "Total consumption:": "Всего потреблено:",
    "Lowest estimated bill": "Самый низкий счёт (оценка)",
    "Suppliers": "Поставщики",
    "+ Add supplier (up to 5)": "+ Добавить поставщика (до 5)",
    "Default rates are illustrative figures based on typical Spanish market offers — always check the current tariff sheet (hoja de información) before switching supplier.": "Ставки по умолчанию примерные, мы взяли их из типичных предложений на испанском рынке. Прежде чем менять поставщика, проверьте его актуальные условия (hoja de información).",
    "Supplier comparison": "Сравнение поставщиков",
    "Supplier": "Поставщик",
    "Power": "Мощность",
    "Energy": "Энергия",
    "Tax (5.11%)": "Налог (5,11%)",
    "VAT": "IVA",
    "Saving": "Экономия",
    "Bill breakdown": "Из чего складывается счёт",
    "Results are estimates for educational purposes. Regulated charges (electricity tax, network access, metering) change over time and your actual bill may differ.": "Это примерный расчёт для ознакомления. Регулируемые платежи (налог на электричество, доступ к сети, счётчик) со временем меняются, поэтому настоящий счёт может отличаться.",
    "Paying too much for electricity? Share this calculator.": "Кто-то из друзей переплачивает за свет? Поделитесь калькулятором.",
    # "More Spain calculators" lists (the English keys start with " — ")
    " — ITP, IVA, AJD, notary and registry fees by region.": " — ITP, IVA, AJD, нотариус и реестр по регионам.",
    " — ITP, IVA/IGIC, AJD, notary and registry fees by region.": " — ITP, IVA/IGIC, AJD, нотариус и реестр по регионам.",
    " — compare with a payslip: IRPF, Social Security and the Renta refund.": " — сравните с зарплатой по найму: IRPF, взносы и возврат по Renta.",
    " — compare your salary with working as self-employed: quota and IRPF.": " — сравните зарплату с работой на себя: взнос autónomo и IRPF.",
    " — estimate the monthly bill and compare tariffs, useful for the running costs of a rental.": " — оцените месячный счёт и сравните тарифы: пригодится, чтобы посчитать расходы на сдаваемую квартиру.",
    " — estimate the monthly bill and compare tariffs.": " — оцените месячный счёт и сравните тарифы.",
    " — estimate your monthly bill and compare tariffs.": " — оцените свой месячный счёт и сравните тарифы.",
    " — net yield, cash flow and IRR of a rental flat after tax.": " — чистая доходность, денежный поток и IRR сдаваемой квартиры после налогов.",
    " — quota and IRPF if you are self-employed.": " — взнос и IRPF для самозанятых.",
    " — social security quota and IRPF if you are self-employed, or run your lets as a business.": " — взнос в Seguridad Social и IRPF, если вы работаете на себя или сдаёте жильё как бизнес.",
    " — what changes if you go freelance: Social Security brackets, form 130, IVA and deductions.": " — что изменится, если уйти на фриланс: ступени взносов, форма 130, IVA и вычеты.",
    " — your own region, age, family and months as autónomo.": " — ваш регион, возраст, семья и стаж autónomo.",
    " — your own region, family, flexible pay and the Beckham law.": " — ваш регион, семья, гибкий соцпакет и закон Бекхэма.",
    " — your own rent, mortgage, tax status, cash-on-cash and IRR.": " — ваши аренда, ипотека и налоговый статус, доходность вложенных денег и IRR.",
    " — your payslip after IRPF and Social Security, every region compared.": " — зарплата на руки после IRPF и взносов, все регионы в сравнении.",
    "Autónomo taxes in Spain: the complete guide": "Налоги autónomo в Испании: полное руководство",
    # Region names (the <option> labels; build.py parses the English ones)
    "Andalusia": "Андалусия",
    "Aragon": "Арагон",
    "Asturias": "Астурия",
    "Balearic Islands": "Балеарские острова",
    "Basque Country": "Страна Басков",
    "Canary Islands": "Канарские острова",
    "Cantabria": "Кантабрия",
    "Castilla and Leon": "Кастилия и Леон",
    "Castilla-La Mancha": "Кастилия-Ла-Манча",
    "Catalonia": "Каталония",
    "Ceuta": "Сеута",
    "Extremadura": "Эстремадура",
    "Galicia": "Галисия",
    "La Rioja": "Ла-Риоха",
    "Madrid": "Мадрид",
    "Melilla": "Мелилья",
    "Murcia": "Мурсия",
    "Navarre": "Наварра",
    "Valencian Community": "Валенсийское сообщество",
    # Shared calculator UI
    "Item": "Статья",
    "Amount": "Сумма",
    "Per month": "В месяц",
    "Per year": "В год",
    "Region": "Регион",
    "Parameters": "Параметры",
    "Property type": "Тип жилья",
    "Reset to defaults": "Сбросить",
    "Personalise this calculation": "Настроить расчёт под себя",
    "Personalise it in the Spain salary calculator": "Настроить в калькуляторе зарплаты",
    "Spain Salary Calculator": "Калькулятор зарплаты",
    "Versus Madrid": "К Мадриду",
    "reference": "ориентир",
    "Lower": "Меньше:",
    "Higher": "Больше:",
    "Lower price": "Дешевле:",
    "Higher price": "Дороже:",
    "Net a month": "На руки в месяц",
    "Net a year": "На руки в год",
    "month": "мес.",
    "months": "мес.",
    "years": "лет",
    "yr": "год",
    "a month": "в месяц",
    "a year": "в год",
    "{amount} a month": "{amount} в месяц",
    "€/mo": "€/мес.",
    "€/yr": "€/год",
    "%/yr": "% в год",
    "€ / yr ·": "€ в год ·",
    "% of price": "% цены",
    "% of rent": "% аренды",
    # Link grids (partials/*-links.html, *_links())
    "Net salary for other common wages": "Зарплата на руки по сумме брутто в год",
    "Net salary by monthly wage": "Зарплата на руки по сумме брутто в месяц",
    "{amount} gross to net in Spain": "{amount} брутто в Испании: сколько на руки",
    "{amount} gross per month to net in Spain": "{amount} брутто в месяц в Испании: сколько на руки",
    "Autónomo net pay by annual net revenue": "Сколько остаётся autónomo при разной прибыли за год",
    "What an autónomo must earn to take home...": "Сколько зарабатывать autónomo, чтобы получать на руки…",
    "Autónomo net pay on {amount} a year in Spain": "Autónomo в Испании, {amount} в год: сколько на руки",
    "What an autónomo must earn to take home {amount} a month": "Сколько зарабатывать autónomo, чтобы получать {amount} в месяц",
    "Rental yield by purchase price": "Доходность аренды по цене жилья",
    "Rental yield on a {amount} property in Spain": "Доходность аренды квартиры за {amount} в Испании",
    # calculator-net-salary.html
    "Spain Net Salary Calculator": "Калькулятор зарплаты в Испании",
    "Your payslip after Social Security and IRPF, what the Renta will refund or charge, and how your take-home pay compares across every region, including the foral Navarre and Basque Country.": "Сколько останется от зарплаты после взносов и IRPF, сколько вернут или попросят доплатить по Renta и сколько вы получали бы на руки в других регионах, включая Наварру и Страну Басков с их собственной (foral) налоговой системой.",
    "Calculator views": "Разделы калькулятора",
    "Tax brackets by region": "Ставки по регионам",
    "Jump to your payslip ↓": "К расчётному листку ↓",
    "Salary": "Зарплата",
    "I know my": "Исходная сумма",
    "Gross salary": "Зарплата брутто",
    "Target net pay": "Нужно на руки",
    "Gross: work out your net pay. Target net: work out the gross salary you need to take home that amount.": "«Зарплата брутто»: посчитаем, сколько вы получите на руки. «Нужно на руки»: посчитаем, какая зарплата брутто для этого нужна.",
    "Amount per": "За какой период сумма",
    "Adjust the amount": "Измените сумму",
    "Payslips a year": "Выплат в год",
    "14 prorated": "14 в 12",
    "14: two extra payslips, usually in June and December. Prorated: the two extras are spread over 12 equal payslips. Your yearly total is the same.": "14: к обычным добавляются две дополнительные выплаты, чаще всего в июне и декабре. «14 в 12»: эти две выплаты распределены по 12 равным. Сумма за год одна и та же.",
    "Where you live": "Где вы живёте",
    "Your tax residence is the region where you spent the most days of the year; it sets the regional half of IRPF. Ceuta and Melilla residents pay 40% of the IRPF.": "Налоги считают по региону, где вы провели больше всего дней в году: от него зависит региональная половина IRPF. Жители Сеуты и Мелильи платят только 40% IRPF.",
    "Payslip withholding uses one national table, so it is the same in every region; the regional difference shows up at the Renta. The Basque Country and Navarre are different: they run their own (foral) IRPF and withholding tables, and the Beckham law does not apply there.": "Удержание из зарплаты считают по единой для страны таблице, поэтому оно одинаково во всех регионах, а разница между ними проявляется в Renta. Исключение — Страна Басков и Наварра: у них свой (foral) IRPF и свои таблицы удержания, а закон Бекхэма там не действует.",
    "Tax regime": "Налоговый режим",
    "Standard": "Обычный",
    "Beckham law": "Закон Бекхэма",
    "Beckham law: special regime for people who moved to Spain for work (art. 93 LIRPF). 24% flat up to €600,000, 47% above, no deductions. Region and family do not change the tax. Not available in Navarre or the Basque Country.": "Закон Бекхэма: особый режим для тех, кто переехал в Испанию работать (ст. 93 LIRPF). Единая ставка 24% до 600\u00a0000\u00a0€, выше — 47%, вычетов нет. Регион и семья на налог не влияют. В Наварре и Стране Басков не действует.",
    "About you": "О вас",
    "Age": "Возраст",
    "Under 65": "До 65",
    "From 65 your personal minimum rises by €1,150, and by €1,400 more from 75.": "С 65 лет личный необлагаемый минимум больше на 1\u00a0150\u00a0€, с 75 — ещё на 1\u00a0400\u00a0€.",
    "Contract": "Договор",
    "Permanent": "Бессрочный",
    "Temporary (under 1 year)": "Временный (до года)",
    "Temporary contracts pay 1.60% unemployment contribution instead of 1.55%, and contracts under a year have a 2% minimum withholding.": "При временном договоре взнос на случай безработицы — 1,60% вместо 1,55%, а если договор короче года, удерживают не меньше 2% IRPF.",
    "Your disability": "Ваша инвалидность",
    "Officially recognised degree. It raises your minimum and your deductible expenses. \"With help\" means you need assistance from others or have reduced mobility.": "Официально признанная степень. Увеличивает личный минимум и вычитаемые расходы. «Нужна помощь» — это когда вы не обходитесь без посторонней помощи или у вас ограничена подвижность.",
    "None or under 33%": "Нет или меньше 33%",
    "33% to 64%": "33–64%",
    "33% to 64%, with help or reduced mobility": "33–64%, нужна помощь или ограничена подвижность",
    "65% or more": "65% и более",
    "Joint tax return": "Совместная декларация",
    "Joint return (tributación conjunta): €3,400 off the base for a married couple, assumed here with a spouse without income; €2,150 for a single parent living with their children. On the payslip this only changes the income below which nothing is withheld, so above about €17,000 the withholding stays the same and the saving comes at the Renta. Basque Country: 4,896 € off the base for any family unit. Navarre: your spouse’s own personal minimum (2,364 €) or +668 € for a single parent, taken off the tax.": "Совместная декларация (tributación conjunta) уменьшает базу на 3\u00a0400\u00a0€ для супругов (считаем, что у супруга нет дохода) и на 2\u00a0150\u00a0€ для родителя, который один живёт с детьми. На удержание из зарплаты она почти не влияет: меняется только порог, ниже которого ничего не удерживают. Поэтому при зарплате выше примерно 17\u00a0000\u00a0€ удержание то же, а экономия приходит с Renta. Страна Басков: минус 4\u00a0896\u00a0€ из базы для любой семьи. Наварра: из налога вычитают личный минимум супруга (2\u00a0364\u00a0€) или ещё 668\u00a0€ для одинокого родителя.",
    "No, individual return": "Нет, индивидуальная",
    "Married, spouse without income": "В браке, у супруга нет дохода",
    "Single parent with children": "Один родитель с детьми",
    "Moved town for this job": "Переезд ради этой работы",
    "Geographic mobility: if you accepted a job that made you move your home to another municipality, you deduct €2,000 more in the year of the move and the next one.": "Вычет за переезд: если ради новой работы вы сменили жильё и переехали в другой муниципалитет, в год переезда и в следующий можно вычесть ещё 2\u00a0000\u00a0€.",
    "Family": "Семья",
    "Children under 3": "Дети до 3 лет",
    "Children (and adopted or fostered children) under 3 who live with you. Each adds an extra €2,800 to the minimum.": "Дети младше 3 лет, которые живут с вами, в том числе усыновлённые и приёмные. За каждого личный минимум больше ещё на 2\u00a0800\u00a0€.",
    "Children 3–24": "Дети 3–24 лет",
    "Children aged 3 to 24 who live with you and earn under €8,000 a year. Disabled children count at any age.": "Дети от 3 до 24 лет, которые живут с вами и зарабатывают меньше 8\u00a0000\u00a0€ в год. Дети с инвалидностью учитываются в любом возрасте.",
    "Shared with the other parent": "Пополам с другим родителем",
    "Each parent applies half of the child minimum when both are entitled to it, e.g. with shared custody or separate tax returns.": "Если право на минимум за ребёнка есть у обоих родителей, каждый берёт половину: например, при совместной опеке или раздельных декларациях.",
    "Children with a disability": "Дети с инвалидностью",
    "Add a child with an officially recognised disability. They must also be counted above.": "Добавьте ребёнка с официально признанной инвалидностью. Выше его тоже нужно учесть.",
    "Add child": "Добавить",
    "Parents 65–74": "Родители 65–74 лет",
    "Parents or grandparents aged 65 to 74 who live with you at least half the year and earn under €8,000.": "Родители, бабушки и дедушки 65–74 лет, которые живут с вами не меньше полугода и получают меньше 8\u00a0000\u00a0€ в год.",
    "Parents 75+": "Родители 75+",
    "Parents or grandparents aged 75 or older who live with you. Each adds €1,400 on top.": "Родители, бабушки и дедушки от 75 лет, которые живут с вами. За каждого ещё 1\u00a0400\u00a0€.",
    "Parents with a disability": "Родители с инвалидностью",
    "Add a parent or grandparent with an officially recognised disability who lives with you. Count them above if 65 or older; a younger one is counted automatically.": "Добавьте родителя, бабушку или дедушку с официально признанной инвалидностью, если они живут с вами. Тех, кому 65 и больше, учтите и выше; кто младше, посчитаются автоматически.",
    "Add parent": "Добавить",
    "Flexible pay": "Гибкий соцпакет",
    "Benefits paid instead of salary are free of IRPF up to a limit, but still pay Social Security.": "Льготы вместо части зарплаты не облагаются IRPF в пределах лимита, но взносы в Seguridad Social с них всё равно платят.",
    "Health insurance": "Медстраховка",
    "Private health insurance through your employer. Tax-free up to €500 per insured person (€1,500 if disabled).": "Частная медстраховка через работодателя. Без налога до 500\u00a0€ на застрахованного (1\u00a0500\u00a0€ при инвалидности).",
    "People": "Человек",
    "Insured people: you, your spouse and children. €500 each is tax-free.": "Сколько человек застраховано: вы, супруг, дети. На каждого 500\u00a0€ без налога.",
    "{label}: how it is paid": "{label}: как оплачивается",
    "From my salary": "Из моей зарплаты",
    "On top of salary": "Сверх зарплаты",
    "Meal card": "Карта на питание",
    "Ticket or card for meals on working days. Tax-free up to €11 a day (about €2,420 a year).": "Талоны или карта на обеды в рабочие дни. Без налога до 11\u00a0€ в день (около 2\u00a0420\u00a0€ в год).",
    "Public transport": "Транспорт",
    "Transport card for commuting. Tax-free up to €1,500 a year.": "Проездной для дороги на работу. Без налога до 1\u00a0500\u00a0€ в год.",
    "Nursery": "Ясли",
    "Nursery school fees for children under 3, paid to the school. Fully tax-free.": "Плата за ясли для детей до 3 лет, которую перечисляют напрямую яслям. Полностью без налога.",
    "Pension and more": "Пенсия и прочее",
    "Your pension plan": "Ваш пенсионный план",
    "What you pay into a pension plan. It reduces your taxable base by up to €1,500, or more through a company plan.": "Сколько вы сами вносите в пенсионный план. Это уменьшает налоговую базу максимум на 1\u00a0500\u00a0€, а в корпоративном плане — и на большую сумму.",
    "Employer pension": "Взнос работодателя",
    "What your employer pays into your company pension plan. It is taxable pay, but you deduct it again, up to €8,500.": "Сколько работодатель вносит в ваш корпоративный пенсионный план. Это облагаемый доход, но его тут же вычитают, до 8\u00a0500\u00a0€.",
    "Hours a week": "Часов в неделю",
    "Used for your net hourly pay (hours × 52 weeks).": "Нужно, чтобы посчитать, сколько вы получаете на руки за час (часы × 52 недели).",
    "Accident insurance": "Страхование от несчастных случаев",
    "Workplace accident premium (AT/EP) your employer pays. It depends on the activity: about 1.5% for offices, up to 7% for construction.": "Взнос на случай производственных травм (AT/EP), его платит работодатель. Зависит от вида деятельности: около 1,5% для офиса, до 7% для стройки.",
    "Your monthly payslip": "Ваш расчётный листок за месяц",
    "Monthly payslip breakdown": "Расчётный листок по статьям",
    "You keep": "Вам остаётся",
    "At the Renta": "По Renta",
    "Payslip withholding vs the tax you really owe": "Сколько удержали и сколько налога вы должны",
    "Where your employer's money goes": "Куда уходят деньги работодателя",
    "How it's calculated": "Как мы это считаем",
    "Social Security": "Взносы в Seguridad Social",
    "Annual IRPF (your Renta)": "IRPF за год (ваша Renta)",
    "Tax brackets": "Ступени налога",
    "Combine state and regional": "Сложить государственную и региональную",
    "Tax brackets, scrolls horizontally": "Ступени налога, прокручивается по горизонтали",
    "Payslip withholding": "Удержание из зарплаты",
    "Employer cost": "Во сколько вы обходитесь работодателю",
    "The same salary in every region": "Та же зарплата в каждом регионе",
    "Net pay by region, scrolls horizontally": "Сумма на руки по регионам, прокручивается по горизонтали",
    "Difference": "Разница",
    "IRPF brackets, scrolls horizontally": "Ступени IRPF, прокручивается по горизонтали",
    "Taxable base": "Налоговая база",
    "State": "Гос.",
    "h": "ч",
    "Regional": "Рег.",
    "Every region at a glance": "Все регионы сразу",
    "Combined state and regional rate on the first euro, at 30,000 €, at 60,000 € and at the top. Click a region to see its full scale.": "Государственная и региональная ставки вместе: на первый евро, при 30\u00a0000\u00a0€, при 60\u00a0000\u00a0€ и максимальная. Нажмите на регион, чтобы увидеть всю шкалу.",
    "Rates by region, scrolls horizontally": "Ставки по регионам, прокручивается по горизонтали",
    "First €": "1-й €",
    "30,000 €": "30\u00a0000\u00a0€",
    "60,000 €": "60\u00a0000\u00a0€",
    "Top": "Макс.",
    "Top from": "Макс. с",
    "Share your calculation: the link keeps every setting.": "Поделитесь расчётом: ссылка сохраняет все настройки.",
    # calculator-net-salary-amount.html
    "Net a month, 12 payments": "На руки в месяц, 12 выплат",
    "{amount} on the payslip": "{amount} в расчётном листке",
    "Net a month, 14 payments": "На руки в месяц, 14 выплат",
    "plus 2 extra payslips of {amount}": "плюс 2 дополнительные выплаты по {amount}",
    "from {amount} gross": "из {amount} брутто",
    "From {amount} gross to net": "От {amount} брутто до суммы на руки",
    "Employee Social Security (6.5%)": "Взносы работника в Seguridad Social (6,5%)",
    "IRPF income tax": "Подоходный налог IRPF",
    "Net pay after the Renta": "На руки после Renta",
    "Effective rate (Social Security + IRPF)": "Эффективная ставка (взносы + IRPF)",
    "Tax on your next euro (IRPF)": "Налог на следующий евро (IRPF)",
    "IRPF withheld on your payslips": "Ставка удержания IRPF из зарплаты",
    "Expected Renta refund": "Ожидаемый возврат по Renta",
    "Expected Renta payment": "Ожидаемая доплата по Renta",
    "What the employer pays in total": "Сколько всего платит работодатель",
    "{amount} gross in every region": "{amount} брутто в каждом регионе",
    "Net pay after the Renta, best first. Madrid is highlighted.": "Сумма на руки после Renta, от большей к меньшей. Мадрид выделен.",
    "Neighbouring wages": "Соседние суммы зарплаты",
    "Estimate based on the {year} Social Security rates and AEAT IRPF scales; regional deductions are not included. Not tax advice.": "Оценка по ставкам Seguridad Social и шкалам IRPF налоговой (AEAT) за {year} год, без региональных вычетов. Это не налоговая консультация.",
    # calculator-autonomo.html
    "Autónomo Tax Calculator Spain": "Калькулятор налогов autónomo",
    "Taxes for autónomos in Spain, whether you freelance or are self-employed: Social Security quota + IRPF by region, income and family situation.": "Сколько платит autónomo в Испании, фрилансер или другой самозанятый: взнос в Seguridad Social и IRPF с учётом региона, дохода и семьи.",
    "Annual net revenues": "Прибыль за год",
    "Your total annual net revenue before any deductions. This is the starting point for all calculations — SS bracket, expenses deduction, and IRPF base are all derived from this figure.": "Ваша прибыль за год, то есть доход после расходов на работу, до любых вычетов. От неё считается всё остальное: ступень взносов, вычет расходов и база IRPF.",
    "Tax region": "Налоговый регион",
    "Your autonomous community determines the regional half of your IRPF. Each region sets its own tax brackets and rates independently. Madrid is the lowest (top rate ~20.5%), Valencia among the highest (top rate ~29.5%).": "От автономного сообщества зависит региональная половина IRPF: каждое само устанавливает ступени и ставки. Самые низкие — в Мадриде (максимум около 20,5%), одни из самых высоких — в Валенсийском сообществе (максимум около 29,5%).",
    "Navarre and the Basque Country use a separate foral tax system and aren't supported yet.": "Наварры и Страны Басков в калькуляторе пока нет: у них своя (foral) налоговая система.",
    "Autónomo type": "Какой вы autónomo",
    "Affects the SS bracket deduction: Individual = 7% of revenue (no cap). Director of your own SL = 3% (no cap). IRPF always uses a flat 10% deduction for everyone, on net profit after Social Security (max €3,000 in 2026).": "Влияет на вычет при расчёте ступени взносов: обычный autónomo вычитает 7% прибыли, директор своей компании (SL) — 3%, оба без предела. Для IRPF вычет у всех одинаковый: 10% от прибыли после взносов (в 2026 году не больше 3\u00a0000\u00a0€).",
    "Individual freelancer": "Обычный autónomo",
    "Company director / shareholder": "Директор или совладелец компании",
    "Time as autónomo": "Стаж autónomo",
    "New autonomos (first 12 months) pay a flat Tarifa Plana of €80/month plus the MEI levy, about €88.65/month in 2026. After month 12, the standard bracket-based quota applies.": "Новые autónomos первые 12 месяцев платят льготный взнос (tarifa plana): 80\u00a0€ в месяц плюс сбор MEI, в 2026 году всего около 88,65\u00a0€. После 12-го месяца взнос обычный, по ступени дохода.",
    "< 1 year (tarifa plana ≈ €89/mo)": "Меньше года (tarifa plana ≈ 89\u00a0€/мес.)",
    "1–2 years": "1–2 года",
    "> 2 years": "Больше 2 лет",
    "Personal circumstances (optional)": "Личная ситуация (необязательно)",
    "Age affects your personal minimum allowance, which reduces IRPF. Under 65: base €5,550. Age 65–74: +€1,150. Age 75+: +€1,400 additional. These are the state amounts; Madrid, Valencia, Andalucía and some other regions use higher ones for the regional half.": "От возраста зависит личный необлагаемый минимум, который уменьшает IRPF. До 65 лет: 5\u00a0550\u00a0€. 65–74 года: +1\u00a0150\u00a0€. С 75 лет: ещё +1\u00a0400\u00a0€. Это государственные суммы; в Мадриде, Валенсийском сообществе, Андалусии и некоторых других регионах для региональной половины они выше.",
    "Dependent children": "Дети на иждивении",
    "Dependent children (under 25, living with you, income under €8,000/yr) increase your personal minimum: 1st child +€2,400 · 2nd +€2,700 · 3rd +€4,000 · 4th+ +€4,500 each (state amounts; several regions use higher ones for the regional half).": "Дети на иждивении (младше 25 лет, живут с вами, доход меньше 8\u00a0000\u00a0€ в год) увеличивают личный минимум: первый +2\u00a0400\u00a0€ · второй +2\u00a0700\u00a0€ · третий +4\u00a0000\u00a0€ · четвёртый и каждый следующий +4\u00a0500\u00a0€ (это государственные суммы; в ряде регионов для региональной половины они выше).",
    "Of which under 3 years old": "Из них младше 3 лет",
    "Each child under 3 adds an extra €2,800 (state amount; higher in some regions) to your personal minimum on top of the base child allowance. Must not exceed the total number of dependent children.": "За каждого ребёнка младше 3 лет личный минимум больше ещё на 2\u00a0800\u00a0€ сверх обычной суммы на ребёнка (государственная сумма; в некоторых регионах выше). Число не может быть больше, чем всего детей на иждивении.",
    "Disability level": "Степень инвалидности",
    "Disability allowances added to your personal minimum: 33–64% disability +€3,000 (plus €3,000 more with reduced mobility, total €6,000) · 65%+ disability +€12,000 always (€9,000 + €3,000 mobility supplement).": "Прибавка к личному минимуму: при инвалидности 33–64% +3\u00a0000\u00a0€ (и ещё 3\u00a0000\u00a0€ при ограниченной подвижности, всего 6\u00a0000\u00a0€) · при 65% и более всегда +12\u00a0000\u00a0€ (9\u00a0000\u00a0€ + 3\u00a0000\u00a0€ надбавки за подвижность).",
    "None": "Нет",
    "33%+ (moderate)": "33%+ (средняя)",
    "65%+ (severe)": "65%+ (тяжёлая)",
    "Reduced mobility": "Ограничена подвижность",
    "Reduced mobility (movilidad reducida) or need for third-party assistance: adds €3,000 on top of a 33–64% disability allowance (total €6,000). At 65%+ disability the €3,000 supplement applies automatically.": "Ограниченная подвижность (movilidad reducida) или нужна посторонняя помощь: ещё 3\u00a0000\u00a0€ к прибавке за инвалидность 33–64% (всего 6\u00a0000\u00a0€). При 65% и более эти 3\u00a0000\u00a0€ добавляются автоматически.",
    "Dependent parents 65+": "Родители 65+ на иждивении",
    "Each cohabiting parent over 65 (or disabled, any age) adds €1,150. They must live with you and have annual income under €8,000 (excl. exempt income).": "За каждого родителя старше 65 лет (или с инвалидностью в любом возрасте) +1\u00a0150\u00a0€. Родитель должен жить с вами и получать меньше 8\u00a0000\u00a0€ в год, не считая необлагаемых доходов.",
    "Of which over 75": "Из них старше 75 лет",
    "Each cohabiting parent over 75 adds an extra €1,400 on top of the €1,150 above. Cannot exceed the number of dependent parents 65+. Same cohabitation and income conditions apply.": "За каждого родителя старше 75 лет ещё +1\u00a0400\u00a0€ к указанным 1\u00a0150\u00a0€. Число не может быть больше, чем всего родителей 65+. Условия те же: живёт с вами, доход в пределах лимита.",
    "Tarifa plana — flat €80/month for first 12 months, plus the MEI levy (≈ €88.65/month charged). €80 was set for 2023–2025; no 2026 rule has fixed a new amount yet, so this is an estimate.": "Льготный взнос (tarifa plana) — 80\u00a0€ в месяц первые 12 месяцев плюс сбор MEI, всего списывают около 88,65\u00a0€ в месяц. Сумму 80\u00a0€ установили на 2023–2025 годы, а на 2026 год новую пока не утвердили, поэтому это оценка.",
    "60% Ceuta/Melilla reduction applied (art. 68.4 LIRPF). It covers income earned in Ceuta or Melilla, so this assumes your activity is carried on there.": "Учтена скидка 60% для Сеуты и Мелильи (ст. 68.4 LIRPF). Она действует только на доход, заработанный в этих городах, поэтому мы считаем, что вы работаете там.",
    "Net take-home": "Остаётся на руки",
    "Monthly SS": "Взнос в месяц",
    "SS bracket": "Ступень",
    "Total IRPF": "IRPF всего",
    "effective rate": "эффективная ставка",
    "Total tax burden": "Взносы и налог всего",
    "SS": "Взносы",
    "Net": "На руки",
    "Gross revenues": "Прибыль за год",
    "Social Security (annual)": "Взносы в Seguridad Social за год",
    "General expenses deduction (IRPF · 10% after SS)": "Вычет на общие расходы (IRPF · 10% после взносов)",
    "SS bracket basis (expenses deduction)": "Вычет на общие расходы (для ступени взносов)",
    "Reduced net income": "База IRPF",
    "IRPF — state component": "IRPF — гос. часть",
    "IRPF — regional component": "IRPF — рег. часть",
    "How IRPF is calculated": "Как считается IRPF",
    "Effective SS rate:": "Эффективная ставка взносов:",
    "Effective IRPF rate:": "Эффективная ставка IRPF:",
    "Total tax burden:": "Взносы и налог вместе:",
    "Results are approximate and for educational purposes only. Tax rules change frequently. Consult a gestor or tax advisor for professional advice.": "Расчёт примерный и нужен только для ознакомления. Налоговые правила часто меняются, поэтому за консультацией обратитесь к хестору (gestor) или налоговому консультанту.",
    "Know a fellow autónomo? Share this calculator.": "Знаете других autónomos? Поделитесь калькулятором.",
    # calculator-autonomo-amount.html
    "Assumes {year} rules, an established autónomo (2+ years), individual, living in Madrid, age 35, no dependants. Net revenue means income after business expenses, before Social Security and IRPF.": "Расчёт по правилам {year} года: обычный autónomo (не директор компании) со стажем от 2 лет, живёт в Мадриде, 35 лет, без иждивенцев. Прибыль — это доход после расходов на работу, до взносов и IRPF.",
    "Net revenue needed a year": "Нужная прибыль за год",
    "First year, tarifa plana": "Первый год, льготный взнос",
    "You take home": "Вам остаётся",
    "a month after quota and IRPF": "в месяц после взноса и IRPF",
    "Net a month, established": "На руки в месяц, обычный взнос",
    "{amount} quota a month": "взнос {amount} в месяц",
    "Net a month, tarifa plana": "На руки в месяц, льготный взнос",
    "first 12 months, €80 + MEI quota": "первые 12 месяцев, взнос 80\u00a0€ + MEI",
    "from {amount} net revenue": "из {amount} прибыли",
    "From {amount} net revenue to take-home pay": "От {amount} прибыли до суммы на руки",
    "Net revenue": "Прибыль",
    "Social Security quota ({amount} a month, bracket {bracket})": "Взносы в Seguridad Social ({amount} в месяц, ступень {bracket})",
    "IRPF income tax ({rate} of revenue)": "Подоходный налог IRPF ({rate} прибыли)",
    "Take-home pay": "На руки",
    "Total burden (Social Security + IRPF)": "Взносы и IRPF вместе",
    "IRPF taxable base (after quota and {amount} allowance)": "База IRPF (после взносов и вычета {amount})",
    "Personal minimum": "Личный необлагаемый минимум",
    "{amount} net revenue in every region": "{amount} прибыли в каждом регионе",
    "Take-home pay after Social Security and IRPF, best first. Madrid is highlighted.": "Сумма на руки после взносов и IRPF, от большей к меньшей. Мадрид выделен.",
    "Take-home pay by region, scrolls horizontally": "Сумма на руки по регионам, прокручивается по горизонтали",
    "Neighbouring amounts": "Соседние суммы",
    # calculator-property-buying-cost.html
    "Spain Property Buying Cost Calculator": "Калькулятор расходов на покупку жилья в Испании",
    "ITP, IVA/IGIC & AJD stamp duty plus notary and registry fees — by region.": "Налоги ITP, IVA/IGIC и AJD, а также нотариус и реестр по регионам.",
    "Property price": "Цена жилья",
    "The agreed purchase price of the property. All taxes (ITP, IVA/IGIC, AJD) are calculated as a percentage of this figure. Minimum €10,000.": "Цена, о которой вы договорились. Все налоги (ITP, IVA/IGIC, AJD) считаются в процентах от неё. Минимум 10\u00a0000\u00a0€.",
    "Your autonomous community sets the ITP transfer-tax rate (3–13%) and the AJD stamp-duty rate (0–1.5%). Madrid and Navarre are among the cheapest at 6% ITP; Catalunya tops out at 13% on high-value resales.": "Автономное сообщество устанавливает ставки налога на передачу имущества ITP (3–13%) и гербового сбора AJD (0–1,5%). В Мадриде и Наварре ITP один из самых низких, 6%, а в Каталонии за дорогое вторичное жильё он доходит до 13%.",
    "ITP rates shown are general rates — reduced rates may apply for first homes, under-35s, families and rural areas.": "Здесь общие ставки ITP. Для первого жилья, покупателей до 35 лет, семей и сельской местности ставка может быть льготной.",
    "Resale (second-hand) homes pay ITP transfer tax. New builds pay 10% IVA plus AJD stamp duty. Instead of IVA, the Canary Islands charge 7% IGIC, and Ceuta (0.5%) and Melilla (4%) charge IPSI. You never pay both.": "За вторичку платят налог на передачу имущества ITP, за новостройку — 10% IVA и гербовый сбор AJD. Вместо IVA на Канарах берут IGIC 7%, а в Сеуте (0,5%) и Мелилье (4%) — IPSI. ITP и IVA вместе не платят никогда.",
    "Resale (second-hand)": "Вторичка",
    "New build": "Новостройка",
    "Calculate buying costs": "Рассчитать расходы",
    "Total buying costs": "Расходы на покупку всего",
    "Total taxes": "Налоги всего",
    "Notary & Registry": "Нотариус и реестр",
    "Cost breakdown": "Из чего складываются расходы",
    "You may qualify for a reduced rate": "Возможно, вам положена льготная ставка",
    "Reduced ITP or AJD rates may apply if: you are under 35, this is your first home, you have a large family (3+ children) or a disability ≥33%. Check with your regional tax authority (comunidad autónoma).": "Ставка ITP или AJD может быть ниже, если вам меньше 35 лет, это ваше первое жильё, у вас многодетная семья (3+ детей) или инвалидность от 33%. Уточните в налоговой своего региона (comunidad autónoma).",
    "Buying in Spain? Share this calculator.": "Кто-то из друзей покупает жильё в Испании? Поделитесь калькулятором.",
    # calculator-rental-yield.html
    "Spain Rental Yield Calculator": "Калькулятор доходности аренды в Испании",
    "Net rental yield after tax, gross yield, cash-on-cash, IRR and monthly cash flow — for residents and non-residents, with Spanish purchase, rental and sale taxes.": "Доходность до расходов и чистая после налогов, доходность вложенных денег (cash-on-cash), IRR и денежный поток в месяц. Для резидентов и нерезидентов, с испанскими налогами на покупку, аренду и продажу.",
    "Jump to results ↓": "К результатам ↓",
    "Purchase": "Покупка",
    "Purchase price": "Цена покупки",
    "The agreed price of the property. Purchase taxes are calculated on it. Minimum €10,000.": "Цена, о которой вы договорились. От неё считаются налоги на покупку. Минимум 10\u00a0000\u00a0€.",
    "Your autonomous community sets the ITP transfer-tax rate (3–13%) and the AJD stamp-duty rate (0–1.5%) used for the purchase.": "Автономное сообщество устанавливает ставки налога на передачу имущества ITP (3–13%) и гербового сбора AJD (0–1,5%), по которым считается покупка.",
    "Resale homes pay ITP transfer tax. New builds pay 10% IVA plus AJD stamp duty. Instead of IVA, the Canary Islands charge 7% IGIC, and Ceuta (0.5%) and Melilla (4%) charge IPSI. You never pay both.": "За вторичку платят налог на передачу имущества ITP, за новостройку — 10% IVA и гербовый сбор AJD. Вместо IVA на Канарах берут IGIC 7%, а в Сеуте (0,5%) и Мелилье (4%) — IPSI. ITP и IVA вместе не платят никогда.",
    "Resale": "Вторичка",
    "Closing costs": "Расходы на сделку",
    "Notary, land registry, gestoría and valuation, as a percentage of the price. Purchase tax is added separately. 1.5–2.5% is typical.": "Нотариус, реестр недвижимости, хестория и оценка в процентах от цены. Налог на покупку добавляется отдельно. Обычно это 1,5–2,5%.",
    "Include renovation": "С ремонтом",
    "Add an initial renovation. It is added to your cash outlay and amortized separately, and the flat is not rented during the works.": "Ремонт сразу после покупки. Его стоимость добавляется к вашим вложениям и амортизируется отдельно, а пока идут работы, квартира не сдаётся.",
    "Renovation cost": "Стоимость ремонта",
    "Works duration": "Срок работ",
    "Months of the first year without rent.": "Сколько месяцев в первый год квартира не сдаётся.",
    "Value after repairs": "Стоимость после ремонта",
    "Estimated market value once the works are done. The sale price grows from this value.": "Сколько квартира будет стоить на рынке после работ. От этой суммы считается рост до цены продажи.",
    "Rent & costs": "Аренда и расходы",
    "Monthly rent": "Аренда в месяц",
    "Rent you charge per month in year 1, before vacancy.": "Сколько вы берёте за месяц в первый год, без учёта простоя.",
    "Vacancy": "Простой",
    "Share of the year the flat stands empty or unpaid.": "Какую часть года квартира пустует или за неё не платят.",
    "Rent growth": "Рост аренды",
    "Yearly rent increase. Regulated residential leases are limited by the rent-update index.": "На сколько аренда растёт за год. В обычных договорах аренды жилья рост ограничен официальным индексом.",
    "IBI": "IBI",
    "Annual municipal property tax (Impuesto sobre Bienes Inmuebles).": "Ежегодный муниципальный налог на недвижимость (Impuesto sobre Bienes Inmuebles).",
    "Community fee": "Comunidad",
    "Monthly homeowners association fee.": "Ежемесячный взнос на содержание дома в сообщество собственников.",
    "Home insurance": "Страховка жилья",
    "Rent insurance": "Страховка от неуплаты",
    "Optional non-payment insurance.": "Необязательная: на случай, если арендатор перестанет платить.",
    "Maintenance": "Обслуживание",
    "Repairs and upkeep as a percentage of rent.": "Мелкий ремонт и содержание квартиры в процентах от аренды.",
    "Management": "Управление",
    "Property manager fee as a percentage of rent. 0 if you self-manage.": "Комиссия управляющего в процентах от аренды. 0, если управляете сами.",
    "Expense growth": "Рост расходов",
    "Yearly increase of IBI, community fee and insurance. Maintenance and management follow the rent.": "На сколько за год дорожают IBI, comunidad и страховки. Обслуживание и управление растут вместе с арендой.",
    "Rent and expense growth start in year 2, so the year-1 yields and monthly cash flow stay the same. They move the IRR, profit when sold, the chart and the year-by-year table.": "Аренда и расходы растут со второго года, поэтому доходность и денежный поток первого года от этого не меняются. Меняются IRR, прибыль при продаже, график и таблица по годам.",
    "Financing": "Финансирование",
    "Use a mortgage": "С ипотекой",
    "Down payment": "Первый взнос",
    "Share of the price paid in cash. Taxes and costs are paid in cash on top.": "Доля цены, которую вы платите своими деньгами. Налоги и расходы вы тоже платите сами, сверх этой суммы.",
    "Interest rate": "Ставка по кредиту",
    "Fixed annual rate.": "Фиксированная годовая ставка.",
    "Term": "Срок",
    "Opening fee": "Комиссия банка",
    "One-off bank fee, paid in cash.": "Разовая комиссия за выдачу ипотеки, её вы платите своими деньгами.",
    "Tax residency": "Налоговое резидентство",
    "Residents pay IRPF at their marginal rate. Non-residents pay IRNR: 19% (EU/EEA, on net income) or 24% (outside the EU/EEA, on gross rent).": "Резиденты платят IRPF по своей предельной ставке. Нерезиденты платят IRNR: 19% (ЕС/ЕЭЗ, с чистого дохода) или 24% (вне ЕС/ЕЭЗ, со всей арендной платы).",
    "Spanish resident": "Резидент Испании",
    "Non-resident (EU/EEA)": "Нерезидент (ЕС/ЕЭЗ)",
    "Non-resident (outside EU/EEA)": "Нерезидент (вне ЕС/ЕЭЗ)",
    "Marginal IRPF rate": "Предельная ставка IRPF",
    "The rate on your next euro of income (state + regional), typically 19–47%. Rental income is added on top of your other income.": "Ставка на следующий евро дохода (государственная + региональная), обычно 19–47%. Доход от аренды прибавляется к остальным вашим доходам.",
    "Rental reduction": "Вычет по аренде",
    "50%: standard long-term home let. 60%: renovated in the last 2 years, or lease signed before 26 May 2023. 70% / 90%: stressed housing zones, if conditions are met. A new 15–100% scale (RDL 29/2026) applies to leases signed from 1 December 2026. It is not modelled here, see the FAQ.": "50%: обычная долгосрочная аренда жилья. 60%: ремонт за последние 2 года или договор подписан до 26 мая 2023 года. 70% / 90%: зоны с напряжённым рынком жилья, если выполнены условия. Для договоров с 1 декабря 2026 года действует новая шкала 15–100% (RDL 29/2026). Здесь она не учтена, подробнее в вопросах внизу страницы.",
    "Apply the Audiencia Nacional 2025 ruling (net base, under appeal)": "Считать по решению Audiencia Nacional 2025 года (налог с чистого дохода, решение обжалуют)",
    "Judgment of 28 July 2025 (rec. 636/2021) lets non-EU owners deduct expenses. The Supreme Court has admitted an appeal, so the current rule is 24% on gross rent. Tick to see the best case: 24% on net income.": "Решение от 28 июля 2025 года (rec. 636/2021) разрешает собственникам не из ЕС вычитать расходы. Верховный суд принял жалобу на него к рассмотрению, поэтому пока действует прежнее правило: 24% со всей арендной платы. Поставьте галочку, чтобы увидеть лучший случай: 24% с чистого дохода.",
    "Building share of value": "Доля здания в стоимости",
    "Amortization applies to the building only, not the land. Use the construction value ÷ total cadastral value from your IBI bill (valor catastral). 70% is a common default.": "Амортизируют только здание, без земли. Разделите стоимость постройки на всю кадастровую стоимость (valor catastral): обе цифры есть в квитанции IBI. Если не знаете, оставьте 70%, это обычная доля.",
    "Exit": "Продажа",
    "Holding period": "Срок владения",
    "Years until you sell (1–50).": "Через сколько лет вы продадите квартиру (1–50).",
    "Property value growth": "Рост цены жилья",
    "Average yearly increase of the property value.": "На сколько в среднем за год дорожает жильё.",
    "Selling costs": "Расходы на продажу",
    "Agent fee and other costs of selling, as a percentage of the sale price.": "Комиссия агента и другие расходы на продажу в процентах от цены продажи.",
    "Municipal plusvalía": "Муниципальная plusvalía",
    "Local land-value gain tax (plusvalía municipal), paid by the seller. Depends on your town and cadastral data; enter your own estimate.": "Местный налог на рост стоимости земли (plusvalía municipal), его платит продавец. Зависит от города и кадастровых данных, поэтому впишите свою оценку.",
    "Net yield": "Чистая доходность",
    "after expenses & tax, year 1": "после расходов и налога, 1-й год",
    "Gross yield": "До расходов",
    "rent ÷ price": "аренда ÷ цена",
    "Cash-on-cash": "Cash-on-cash",
    "year 1, on cash invested": "1-й год, на вложенные деньги",
    "Cash flow / month": "Денежный поток / мес.",
    "year 1, after tax": "1-й год, после налога",
    "incl. sale": "с учётом продажи",
    "Cash needed up front": "Нужно своих денег",
    "Profit when sold": "Прибыль при продаже",
    "Your position year by year": "Ваш итог по годам",
    "Total net position (cash + property)": "Чистый итог (деньги + жильё)",
    "Cumulative net cash flow + net equity (value − mortgage).": "Накопленный денежный поток плюс капитал в жилье (стоимость минус остаток ипотеки).",
    "Total equity / asset value": "Капитал в жилье",
    "Property value with yearly appreciation, minus the mortgage still owed.": "Стоимость жилья с учётом ежегодного роста минус остаток ипотеки.",
    "Cumulative net cash flow": "Накопленный денежный поток",
    "Rent after costs, mortgage and tax, minus the cash you put in up front.": "Аренда после расходов, ипотеки и налога минус деньги, вложенные на старте.",
    "Invested capital": "Вложенный капитал",
    "Initial cash outlay + mortgage principal repaid to date.": "Деньги, вложенные на старте, плюс уже погашенная часть ипотеки.",
    "Years since purchase. Tap or hover the chart to read a year.": "Годы с момента покупки. Нажмите на график или наведите курсор, чтобы увидеть цифры за год.",
    "Year-1 rental tax": "Налог на аренду за 1-й год",
    "Over {n} years": {"one": "За {n} год", "few": "За {n} года", "many": "За {n} лет"},
    "Year-by-year table": "Таблица по годам",
    "Year-by-year cash flow table, scrolls horizontally": "Таблица денежного потока по годам, прокручивается по горизонтали",
    "Year": "Год",
    "Rent": "Аренда",
    "Expenses": "Расходы",
    "Mortgage": "Ипотека",
    "Interest": "Проценты",
    "Tax": "Налог",
    "Cash flow": "Поток",
    "Cumulative": "Накоплено",
    "IRR": "IRR",
    "NOI": "NOI",
    "Net operating income": "Чистый операционный доход",
    "Renting out a flat in Spain? Share this calculator.": "Кто-то из друзей сдаёт квартиру в Испании? Поделитесь калькулятором.",
    # calculator-rental-yield-amount.html
    "Net yield, resident": "Чистая доходность, резидент",
    "after costs and tax, year 1": "после расходов и налога, 1-й год",
    "{rent} a month, {annual} a year": "{rent} в месяц, {annual} в год",
    "Cash flow a month": "Денежный поток в месяц",
    "after costs and tax, no mortgage": "после расходов и налога, без ипотеки",
    "Rent needed on a {amount} property": "Какая аренда нужна для жилья за {amount}",
    "Monthly rent for each target gross yield and the net yield it leaves, by tax status. The {pct} row is the Spanish average.": "Какая аренда в месяц даёт нужную доходность до расходов и сколько остаётся чистыми при разном налоговом статусе. Строка {pct} — средняя по Испании.",
    "Rent needed by target yield, scrolls horizontally": "Нужная аренда для каждой доходности, прокручивается по горизонтали",
    "Rent a month": "Аренда в месяц",
    "Rent a year": "Аренда в год",
    "Net, resident": "Чистая, резидент",
    "Net, EU/EEA": "Чистая, ЕС/ЕЭЗ",
    "Net, non-EU": "Чистая, вне ЕС",
    "From {rent} a month to net yield": "От {rent} в месяц до чистой доходности",
    "Rent after 5% vacancy, minus running costs": "Аренда за вычетом 5% простоя и расходов на содержание",
    "Rental tax, Spanish resident": "Налог на аренду, резидент Испании",
    "Rental tax, EU/EEA non-resident (19%)": "Налог на аренду, нерезидент ЕС/ЕЭЗ (19%)",
    "Rental tax, non-EU non-resident (24% on gross rent)": "Налог на аренду, нерезидент вне ЕС (24% со всей арендной платы)",
    "Net yield: resident / EU/EEA / non-EU": "Чистая доходность (резидент / ЕС и ЕЭЗ / вне ЕС)",
    "Purchase tax (ITP, Madrid)": "Налог на покупку (ITP, Мадрид)",
    "Closing costs (2%)": "Расходы на сделку (2%)",
    "Total invested": "Всего вложено",
    "IRR over 30 years, incl. sale": "IRR за 30 лет с учётом продажи",
    "{amount} property in every region": "Жильё за {amount} в каждом регионе",
    "Net yield for a resident at {rent} a month, best first. Madrid is highlighted. Only the purchase tax changes.": "Чистая доходность резидента при аренде {rent} в месяц, от большей к меньшей. Мадрид выделен. Между регионами меняется только налог на покупку.",
    "Net yield by region, scrolls horizontally": "Чистая доходность по регионам, прокручивается по горизонтали",
    "Purchase tax": "Налог на покупку",
    "Neighbouring prices": "Соседние цены",
    "Estimate based on {year} rules: regional ITP tables, art. 23.2 LIRPF reduction, IRNR rates of 19% and 24%. Rent is rounded to €5. Not tax advice. Last tax data verification: October 2026.": "Оценка по правилам {year} года: региональные таблицы ITP, вычет по ст. 23.2 LIRPF, ставки IRNR 19% и 24%. Аренда округлена до 5\u00a0€. Это не налоговая консультация. Последняя проверка налоговых данных: октябрь 2026 года.",

    # --- Calculator links in digests ---
    # STORY_TOOLS anchors ("Calculator:" lines in digests)
    "Autónomo tax calculator: your quota and IRPF": "Калькулятор налогов autónomo: ваш взнос и IRPF",
    "work out what you'd pay as an autónomo": "посчитайте, сколько вы платили бы как autónomo",
    "self-employed in Spain: estimate your net income": "работаете на себя в Испании? Посчитайте, сколько останется на руки",
    "Electricity bill calculator: PVPC vs fixed tariffs": "Калькулятор счёта за электричество: PVPC и фиксированные тарифы",
    "check what your electricity bill should be": "проверьте, каким должен быть ваш счёт за свет",
    "compare your power bill with the PVPC": "сравните свой счёт за свет с PVPC",
    "Rental yield calculator: net yield after tax": "Калькулятор доходности аренды после налогов",
    "does a rental flat in Spain pay off?": "окупается ли квартира под аренду в Испании?",
    "work out net rental yield and cash flow": "посчитайте чистую доходность аренды и денежный поток",
    "Property buying cost calculator: ITP, IVA and fees by region": "Калькулятор расходов на покупку жилья: ITP, IVA и другие платежи по регионам",
    "what buying a home in Spain really costs": "сколько на самом деле стоит купить жильё в Испании",
    "estimate taxes and fees on a home purchase": "посчитайте налоги и расходы при покупке жилья",
    "Spain net salary calculator: take-home pay after IRPF": "Калькулятор зарплаты в Испании: сколько на руки после IRPF",
    "work out your net salary in Spain": "посчитайте зарплату в Испании на руки",
    "what a gross salary means after tax": "сколько остаётся от зарплаты брутто после налогов",
    # story_amount_pages anchors
    "take-home pay on {amount} gross a month": "сколько на руки из {amount} брутто в месяц",
    "net pay on a {amount} gross salary in Spain": "сколько на руки из зарплаты {amount} брутто в Испании",
    "what an autónomo must bill to take home {amount} a month": "сколько зарабатывать autónomo, чтобы получать {amount} в месяц на руки",
    "autónomo net pay on {amount} a year": "сколько остаётся autónomo при {amount} в год",
    "rental yield on a {amount} property in Spain": "доходность аренды жилья за {amount} в Испании",
    # Amount pages: heading of the article links where the page has no video
    "How autónomo tax works": "Как устроены налоги autónomo",
}

# (meta title, meta description) per category, from the keyword map.
CATEGORY_META = {
    "economy": ("Экономика Испании: новости, инфляция и зарплаты", "Новости экономики Испании: ВВП, инфляция, зарплаты и данные Банка Испании. Цифры, которые влияют на ваши расходы и накопления."),
    "politics": ("Политика Испании: новости, законы и выборы | Spanified", "Испанская политика без шума: коалиции, региональные выборы, новые законы и отношения с ЕС. Что решают в Мадриде и что это значит для вас."),
    "work": ("Работа в Испании: новости, SMI и права работников", "Рынок труда Испании: наём, минимальная зарплата (SMI), права работников, забастовки и реформы. Для тех, кто работает здесь или собирается."),
    "property": ("Недвижимость в Испании: цены и ипотека | Spanified", "Новости рынка недвижимости Испании: цены по регионам, законы о жилье и ипотека. Для покупателей, собственников и арендаторов."),
    "events": ("Праздники и забастовки в Испании: что происходит", "Что происходит в Испании: национальные праздники, фестивали, забастовки, влияющие на поездки, и главные культурные события. Коротко."),
    "health": ("Медицина в Испании: новости здравоохранения", "Здравоохранение в Испании: новости государственной системы (SNS), очереди, новые методы лечения и предупреждения. Для тех, кто здесь живёт."),
    "taxes": ("Налоги в Испании: IRPF, Renta и сроки | Spanified", "Налоги в Испании: ставки IRPF, сроки годовой декларации (Renta) и формы 720, вычеты и реформы. Сколько платить и к какому сроку."),
    "visa": ("ВНЖ и визы в Испании: NIE, TIE, цифровой кочевник", "Визы и ВНЖ в Испании: виза цифрового кочевника, закон Бекхэма, оформление NIE и TIE и изменения в правилах для иностранцев."),
    "housing": ("Аренда жилья в Испании: цены и права арендатора", "Аренда в Испании: цены, права арендатора (LAU), выселения и жилищные планы регионов. Куда движется рынок и что вас защищает."),
    "migration": ("Миграция в Испании: новости для иностранцев | Spanified", "Миграция в Испании: статистика приезда, политика интеграции, консульские услуги и истории тех, кто переезжает в страну и из неё."),
    "culture": ("Культура Испании: кино, книги и музеи | Spanified", "Культура Испании на русском: кино, музыка, книги, музеи, археология, еда и праздники. Коротко о том, что обсуждает страна."),
    "science": ("Наука и природа Испании: новости | Spanified", "Наука и природа Испании: открытия испанских учёных, космос, животные, заповедники, море и климат. Простыми словами."),
    "regions": ("По Испании: истории из всех регионов | Spanified", "Истории со всей Испании, от Галисии до Канарских островов: местные проекты, традиции и находки, о которых редко пишут."),
}

# Intro paragraph on the category page.
# H1 of the category pages where it says more than the short name used in menus,
# chips and breadcrumbs. Optional; without an entry the H1 is that name.
CATEGORY_H1 = {
    "economy": "Экономика Испании",
    "politics": "Политика Испании",
    "work": "Работа в Испании",
    "property": "Недвижимость в Испании",
    "events": "События в Испании",
    "health": "Медицина в Испании",
    "taxes": "Налоги в Испании",
    "visa": "ВНЖ и визы в Испании",
    "housing": "Аренда жилья в Испании",
    "migration": "Миграция в Испании",
    "culture": "Культура Испании",
    "science": "Наука и природа Испании",
    "regions": "По Испании",
}

CATEGORY_DESCRIPTIONS = {
    "economy": "Экономика Испании простым языком: рост ВВП, инфляция, занятость, европейские фонды и то, что на самом деле говорит Банк Испании. Следим за цифрами, от которых зависят цены, зарплаты и сбережения.",
    "politics": "Испанская политика без шума: коалиционные договорённости, региональные выборы, новые законы и отношения с ЕС. Коротко о том, что решили в Мадриде и что это значит для живущих в Испании.",
    "work": "Работа в Испании: наём, права работников, минимальная зарплата (SMI), забастовки и трудовые реформы. Важно для тех, кто здесь работает или собирается.",
    "property": "Испанский рынок недвижимости: цены на жильё по регионам, ограничения аренды, новые жилищные законы и ипотека. Для покупателей, арендаторов и собственников.",
    "events": "Что происходит в Испании: национальные праздники, фестивали, забастовки, которые мешают поездкам, и главные культурные и спортивные события. Коротко о жизни страны.",
    "health": "Медицина в Испании: новости государственной системы (SNS), очереди, новые методы лечения и предупреждения о рисках для здоровья. Полезно и тем, кто давно здесь живёт, и тем, кто только приехал.",
    "taxes": "Налоги в Испании без паники: ступени IRPF, сроки (годовая декларация Renta, форма 720), вычеты и реформы. Сколько платить, когда и что изменилось в этом году.",
    "visa": "Визы и ВНЖ в Испании: виза цифрового кочевника, закон Бекхэма, оформление NIE и TIE и изменения в миграционных правилах. Объясняем бумажную сторону жизни в Испании.",
    "housing": "Аренда и доступность жилья в Испании: цены, права арендатора (LAU), статистика выселений и жилищные планы регионов. Куда движется рынок и что защищает арендатора.",
    "migration": "Миграция и жизнь между странами: статистика приезжающих, политика интеграции, консульские услуги и истории тех, кто переезжает в Испанию и из неё. Люди, которые стоят за статистикой.",
    "culture": "Культура Испании: кино, музыка, книги, музеи, археология, еда, праздники и традиции. Коротко о том, что обсуждает страна.",
    "science": "Наука и природа Испании: что открывают учёные страны, а ещё космос, животные, заповедники, море и климат. Простыми словами.",
    "regions": "Истории со всей Испании, от Галисии до Канарских островов: местные проекты, традиции, находки и места, которые меняются. То, что редко попадает в главные новости.",
}

# Lists of (question, answer): the FAQ of /ru/subscribe and of the home page.
SUBSCRIBE_FAQ_ITEMS = [
    ("Как часто приходит письмо?", "Раз в день, около 08:00 по Мадриду, в выходные тоже."),
    ("Это правда бесплатно?", "Да. Платного доступа нет, а ваш адрес нужен только для рассылки «Испании за день». Мы никогда его не продаём."),
    ("Что будет после подписки?", "Мы сразу пришлём письмо для подтверждения. Перейдите по ссылке из него, и рассылка начнёт приходить. Если письма нет несколько минут, проверьте папки «Спам» и «Промоакции»."),
    ("Это пишет ИИ?", "ИИ помогает пересказывать испанские новости и переводит их на русский. Редактор отбирает новости и проверяет пересказы перед каждой отправкой, а у каждой новости есть ссылка на источник, чтобы вы могли всё проверить сами."),
]

FAQ_ITEMS = [
    ("Где читать новости Испании на русском?", "В «Испании за день»: каждое утро выходит бесплатный выпуск с главными новостями Испании простым языком, на сайте и по почте. У каждой новости есть ссылка на испанский источник, если захотите прочитать статью целиком."),
    ("«Испания за день» — это газета или рассылка?", "Это рассылка, а не газета. Своих репортажей мы не пишем: читаем испанские издания, переводим и пересказываем их новости на русском и даём ссылку на каждый источник. ИИ помогает писать пересказы и переводит их на русский, а пересказы перед каждой отправкой проверяет редактор."),
    ("Какие испанские газеты вы пересказываете?", "Мы читаем национальные и региональные издания: El País, Cinco Días, El Mundo, La Vanguardia, elDiario.es, El Confidencial, 20 Minutos, Heraldo, Diario Sur и Expansión, а также агентство Europa Press. Международные новости берём, только если они прямо касаются Испании. У каждой новости указан источник."),
    ("Заменяет ли «Испания за день» газету?", "Нет, она скорее дополняет её. Это пятиминутная ежедневная сводка со ссылками на оригинальные публикации: вы быстро узнаёте главное про аренду, налоги, визы и работу, а подробности читаете в источнике."),
    ("Есть ли бесплатная рассылка об Испании на русском?", "Да, «Испания за день»: одно письмо в день, около 08:00 по Мадриду, семь дней в неделю. За пять минут вы узнаёте новости, которые влияют на жизнь в Испании. Прежде чем подписаться, можно прочитать свежий выпуск на сайте."),
    ("Что такое Spanified?", "Spanified — это проект, который выпускает «Испанию за день», бесплатную рассылку с главными новостями Испании простым языком: аренда, налоги, визы, работа и повседневная жизнь."),
    ("Как часто выходит новый выпуск?", "Каждое утро, семь дней в неделю. Пять минут за кофе, и вы в курсе."),
    ("Это действительно бесплатно?", "Да, и так будет всегда. Ни платного доступа, ни пробного периода, только новости."),
    ("На каком языке рассылка?", "На русском, простым языком. В основе — испанская пресса, которую мы каждое утро читаем от корки до корки. Есть также английское издание Spain Daily и испанское España al Día."),
    ("Где почитать прошлые выпуски?", "Все выпуски остаются в архиве на сайте, их можно открыть по дате."),
]


# --- Amount pages -------------------------------------------------------------
# Sentences of the programmatic calculator pages. `c` is the page context of
# build.py (net_salary_page_context etc.); every amount in it is formatted.

# "in <region>" with its preposition, by region id: "в Мадриде", "в Стране
# Басков", "на Балеарских островах". For another case add a dict like this one.
REGIONS_IN = {
    "andalucia": "в Андалусии",
    "aragon": "в Арагоне",
    "asturias": "в Астурии",
    "baleares": "на Балеарских островах",
    "canarias": "на Канарских островах",
    "cantabria": "в Кантабрии",
    "castilla_la_mancha": "в Кастилии-Ла-Манче",
    "castilla_leon": "в Кастилии и Леоне",
    "catalunya": "в Каталонии",
    "ceuta": "в Сеуте",
    "comunidad_valenciana": "в Валенсийском сообществе",
    "extremadura": "в Эстремадуре",
    "galicia": "в Галисии",
    "la_rioja": "в Ла-Риохе",
    "madrid": "в Мадриде",
    "melilla": "в Мелилье",
    "murcia": "в Мурсии",
    "navarra": "в Наварре",
    "pais_vasco": "в Стране Басков",
}


def region_in(c, which):
    """"в Мадриде" for region_in(c, "best"). c has <which>_id for best, worst
    (net salary, autónomo), cheapest and dearest (rental yield)."""
    name = c.get(which) or c.get(which + "_name")
    return REGIONS_IN.get(c[which + "_id"]) or f"в регионе {name}"


def net_salary_copy(c):
    amount, year = c["amount_eur"], c["calc_year"]
    if c["kind"] == "monthly":
        h1 = f"{amount} брутто в месяц: {c['net_month']} на руки ({year})"
        title = h1
        description = (f"{amount} брутто в месяц в Испании ({c['gross']} в год) — это {c['net_month']} на руки. "
                       f"Расчёт IRPF, взносов в Seguridad Social и разница по регионам.")
        answer = (f"{amount} брутто в месяц при 12 выплатах — это {c['gross']} в год и около "
                  f"{c['net_month']} на руки в месяц в {year} году.")
    else:
        h1 = f"{amount} брутто в год: {c['net_month']} в месяц на руки ({year})"
        title = h1 + " | Spanified"
        if len(title) > 60:
            title = h1
        description = (f"{amount} брутто в год в Испании — это {c['net_month']} в месяц на руки при 12 выплатах "
                       f"или {c['payslip14']} при 14. Расчёт IRPF и взносов по регионам.")
        answer = (f"{amount} брутто в год — это около {c['net_month']} на руки в месяц при 12 выплатах "
                  f"в {year} году, или {c['net_year']} в год.")
    return {"h1": h1, "title": title, "description": description, "answer": answer,
            "faqs": net_salary_faqs(c)}


def net_salary_faqs(c):
    a = c["amount_eur"] + (" брутто в месяц" if c["kind"] == "monthly" else " брутто")
    g = c["gross"]
    if abs(c["refund_value"]) < 1:
        refund = (f"Выйдет примерно в ноль. При зарплате {g} в течение года удерживают почти ровно столько налога, "
                  f"сколько нужно заплатить в Мадриде.")
    elif c["refund_value"] > 0:
        refund = (f"Скорее всего, да. При зарплате {g} в течение года удерживают чуть больше налога, чем нужно, "
                  f"поэтому в Мадриде по Renta вернут около {c['refund']} за год.")
    else:
        refund = (f"Скорее всего, нет. При зарплате {g} в течение года удерживают чуть меньше налога, чем нужно, "
                  f"поэтому в Мадриде по Renta придётся доплатить около {c['refund']}.")
    return [
        (f"Сколько выйдет на руки из {a} в Испании?",
         f"{g} брутто в год — это {c['net_year']} на руки за год, или около {c['net_month']} в месяц при 12 выплатах. "
         f"Взносы работника в Seguridad Social ({c['ss']}) и IRPF ({c['irpf']}) уже вычтены. "
         f"Расчёт по правилам {c['calc_year']} года для Мадрида: без иждивенцев, бессрочный договор."),
        (f"Что выгоднее при зарплате {g}: 12 или 14 выплат?",
         f"За год сумма одна и та же. При 12 выплатах в расчётном листке будет {c['payslip12']} в месяц. При 14 выплатах — "
         f"{c['payslip14']} каждый месяц и ещё две дополнительные выплаты по {c['extra14']}, обычно в июне и декабре."),
        (f"В каком регионе при зарплате {g} налоги меньше всего?",
         f"Самые низкие налоги в Сеуте и Мелилье: там платят только 40% IRPF ({c['ceuta_net']} на руки в год). "
         f"Среди остальных регионов больше всего остаётся {region_in(c, 'best')} ({c['best_net']}), "
         f"меньше всего — {region_in(c, 'worst')} ({c['worst_net']}). Разница — {c['spread']} в год."),
        (f"Вернут ли мне деньги по Renta при зарплате {g}?",
         refund + " Результат зависит от региона и семьи, поэтому посчитайте свой случай в калькуляторе."),
    ]


def rental_yield_copy(c):
    price, year = c["amount_label"], c["calc_year"]
    h1 = f"Квартира за {price} в Испании: доходность аренды"
    return {
        "h1": h1,
        "title": h1,
        "description": (f"Квартира за {price} при аренде {c['rent']} в месяц даёт {c['gross']} до расходов и "
                        f"{c['net_res']} чистой доходности. Какая аренда нужна, расчёт {year}."),
        "answer": (f"Квартира за {price} при аренде {c['rent']} в месяц приносит {c['gross']} до расходов и "
                   f"около {c['net_res']} чистыми, после расходов и налогов, для резидента в Мадриде"
                   + (f". Чтобы получить 6% до расходов, нужна аренда {c['rent6']} в месяц." if c["rent6"] else ".")),
        "faqs": rental_yield_faqs(c),
    }


def rental_yield_faqs(c):
    a = c["amount_label"]
    return [
        (f"При какой аренде квартира за {a} даёт хорошую доходность?",
         f"Годовая аренда = цена × целевая доходность до расходов. Для жилья за {a}: " + "; ".join(
             f"{t['label']} — {t['rent']} в месяц" for t in c["targets"])
         + ". Чистая доходность ниже из-за простоя, IBI, comunidad, страховки, обслуживания и налогов."),
        (f"Какая чистая доходность у квартиры за {a} в Испании?",
         f"При аренде {c['rent']} в месяц ({c['gross']} до расходов) чистая доходность — {c['net_res']} для резидента Испании, "
         f"{c['net_eu']} для нерезидента из ЕС/ЕЭЗ и {c['net_non_eu']} для нерезидента из другой страны: он платит налог "
         f"со всей арендной платы. Расчёт для вторички в Мадриде: IBI {c['ibi']} в год, comunidad {c['community']} в месяц, "
         f"5% простоя и 5% на обслуживание, без ипотеки."),
        (f"Сколько своих денег нужно, чтобы купить жильё за {a} в Испании?",
         f"В Мадриде к цене добавятся {c['tax_madrid']} налога ITP и около {c['closing']} расходов на сделку, всего выйдет {c['upfront']}. "
         f"На материке общая сумма — от {c['cheapest_upfront']} {region_in(c, 'cheapest')} "
         f"до {c['dearest_upfront']} {region_in(c, 'dearest')}, потому что налог на передачу имущества в регионах разный."),
        (f"{c['gross']} до расходов — это хорошая доходность для Испании?",
         f"Это близко к средней по стране доходности до расходов, около 5,5% (Global Property Guide, III квартал 2026 года). "
         f"После расходов и налогов квартира за {a} приносит {c['net_res']} чистыми, поэтому сравнивайте квартиры по чистой "
         f"доходности, а не по цифре из объявления."),
    ]


def autonomo_copy(c):
    r, year = c["revenue"], c["calc_year"]
    if c["kind"] == "monthly":
        h1 = f"Autónomo: сколько заработать ради {c['target']} в месяц"
        answer = (f"Чтобы получать {c['target']} в месяц на руки, autónomo со стажем от двух лет в Мадриде в {year} году "
                  f"нужно около {r} прибыли в год ({c['revenue_month']} в месяц). Из неё вы платите взносы в Seguridad Social "
                  f"({c['quota']} в месяц) и IRPF ({c['irpf']} в год).")
        description = (f"Чтобы получать {c['target']} в месяц на руки, autónomo в Испании нужно около {r} в год после расходов. "
                       f"Взносы и IRPF за {year} год.")
    else:
        h1 = f"Autónomo, {r} в год: {c['net_month']} в месяц на руки"
        answer = (f"С прибыли {r} в год у autónomo со стажем от двух лет в Мадриде в {year} году остаётся на руки около "
                  f"{c['net_month']} в месяц ({c['net_year']} в год). Взносы в "
                  f"Seguridad Social ({c['quota_year']}) и IRPF ({c['irpf']}) уже вычтены.")
        description = (f"Доход {r} в год после расходов: autónomo в Испании остаётся {c['net_month']} в месяц после взносов и IRPF. "
                       f"Расчёт за {year} год.")
    return {"h1": h1, "title": h1, "description": description, "answer": answer,
            "faqs": autonomo_faqs(c)}


def autonomo_faqs(c):
    r, y = c["revenue"], c["calc_year"]
    region_q = f"В каком регионе autónomo с прибылью {r} платит меньше всего?"
    region_a = (f"Самые низкие налоги в Сеуте и Мелилье: с дохода, заработанного там, местные жители платят только 40% IRPF "
                f"({c['ceuta_net']} на руки в год при прибыли {r}). Среди остальных регионов больше всего остаётся "
                f"{region_in(c, 'best')} ({c['best_net']}), меньше всего — {region_in(c, 'worst')} ({c['worst_net']}). "
                f"Разница — {c['spread']} в год. Взносы в Seguridad Social везде одинаковые.")
    tp_a = (f"Первые 12 месяцев новый autónomo платит льготный взнос (tarifa plana) 80 € плюс сбор MEI, всего около 88,65 € "
            f"в месяц. За год это {c['tp_ss_year']} вместо {c['quota_year']}. С прибыли {r} на руки остаётся около "
            f"{c['tp_net_month']} в месяц вместо {c['net_month']}, то есть на {c['tp_gain_month']} больше. "
            f"После первого года взнос зависит от ступени дохода.")
    if c["kind"] == "monthly":
        return [
            (f"Сколько должен зарабатывать autónomo, чтобы получать {c['target']} в месяц в Испании?",
             f"Около {r} прибыли в год ({c['revenue_month']} в месяц), то есть дохода после расходов на работу, но до "
             f"взносов и IRPF. Из этой суммы вы платите взнос {c['quota']} в месяц (ступень {c['bracket']}) и IRPF "
             f"{c['irpf']} в год. Расчёт по правилам {y} года для Мадрида: стаж от двух лет, без иждивенцев."),
            (f"На какую сумму выставлять счета, чтобы получать {c['target']} в месяц?",
             f"К прибыли {c['revenue_month']} в месяц добавьте расходы на работу, а затем IVA, если вы его начисляете. "
             f"Например, при расходах {c['example_costs']} в месяц нужно выставлять около {c['example_invoice']} в месяц без IVA. "
             f"Калькулятор считает от прибыли, поэтому сначала вычтите расходы, а потом вводите свою сумму."),
            (f"Проще ли получать {c['target']} в месяц с льготным взносом (tarifa plana)?",
             f"Да. В первые 12 месяцев достаточно {c['tp_needed']} прибыли в год ({c['tp_needed_month']} в месяц). Это на "
             f"{c['tp_saving']} меньше, чем {r}, которые нужны с обычным взносом: льготный взнос — всего около "
             f"88,65 € в месяц (80 € плюс сбор MEI). С 13-го месяца действует обычный взнос."),
            (f"Зависит ли от региона, сколько останется на руки из {r} прибыли?",
             "Да. " + region_a),
        ]
    return [
        (f"Сколько налогов платит autónomo в Испании с {r} в год?",
         f"С прибыли {r} в год autónomo со стажем от двух лет в Мадриде платит {c['quota_year']} взносов в "
         f"Seguridad Social ({c['quota']} в месяц, ступень {c['bracket']}) и {c['irpf']} IRPF. Всего {c['burden']}, "
         f"или {c['burden_rate']} прибыли (по правилам {y} года, без иждивенцев, возраст 35 лет)."),
        (f"Сколько остаётся autónomo из {r} в год?",
         f"Около {c['net_year']} в год, или {c['net_month']} в месяц, после взносов и IRPF. Здесь {r} — это прибыль, то есть доход "
         f"после расходов на работу, до взносов и IRPF. IRPF считают с {c['irpf_base']}: это прибыль минус "
         f"взносы и минус вычет {c['irpf_deduction']}. Ещё учитывают личный необлагаемый минимум {c['personal_minimum']}."),
        (f"Как льготный взнос (tarifa plana) меняет расчёт при {r} в год?", tp_a),
        (region_q, region_a),
    ]
