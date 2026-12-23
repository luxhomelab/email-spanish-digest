"""Russian specifics: plurals, dates and numbers, story keywords matched by stem,
OG cards in Cyrillic, and the "TODO ru" placeholders the translator replaces."""
import re
from pathlib import Path

import pytest

import build
import lang_ru

ROOT = Path(__file__).parent
NBSP = "\u00a0"


@pytest.mark.parametrize("n, form", [(1, "one"), (21, "one"), (101, "one"), (2, "few"), (4, "few"), (22, "few"),
                                     (0, "many"), (5, "many"), (11, "many"), (12, "many"), (14, "many"), (111, "many"),
                                     ("1 234", "many"), (None, "many")])
def test_plural(n, form):
    assert lang_ru.plural(n) == form


def test_plural_strings_and_fallback(monkeypatch):
    news = {"one": "{n} новость", "few": "{n} новости", "many": "{n} новостей"}
    monkeypatch.setitem(lang_ru.STRINGS, "{n} news", news)
    assert [build.tr("ru", "{n} news", n=n) for n in (1, 3, 11)] == ["1 новость", "3 новости", "11 новостей"]
    monkeypatch.setitem(lang_ru.STRINGS, "{n} news", {"one": None, "few": None, "many": None})
    monkeypatch.setattr(build, "_untranslated", build.defaultdict(set))
    assert build.tr("ru", "{n} news", n=3) == "3 news"
    assert build._untranslated["ru"] == {"{n} news"}


def test_dates_and_numbers():
    assert build.display_date("2026-12-22", "ru") == "22 декабря 2026 года"
    assert build.short_day("2026-12-22", "ru") == "22 дек."
    assert build.eur(300000, "ru") == f"300{NBSP}000{NBSP}€"
    assert build.eur(1500, "ru") == f"1{NBSP}500{NBSP}€"
    assert build.ypct(7.7, lang="ru") == "7,7%"
    assert build.number(1234.5, 2, "ru") == f"1{NBSP}234,50"


# keyword, texts it must find, texts it must not
KEYWORDS = [
    ("ипотека", ["Ставка по ипотеке растёт", "Ипотека дорожает", "без ипотек"], ["ипотечный рынок"]),
    ("автономо", ["взносы автономо", "Автономов станет больше"], ["автономия Каталонии", "автономное сообщество"]),
    ("рынок жилья", ["на рынке жилья", "рынка жилья"], ["рынок труда"]),
    ("доступное жильё", ["доступного жилья", "доступным жильем"], []),
    ("декларация", ["подать декларацию", "две декларации", "деклараций"], []),
    ("повышение", ["повышения зарплат"], ["ставка повышена"]),
    ("новостройка", ["цены новостроек", "в новостройке"], []),
    ("льготный взнос", ["льготного взноса", "льготные взносы"], ["взнос"]),
    ("всеобщие выборы", ["на всеобщих выборах"], ["выборы в Арагоне"]),
    ("иностранец", ["иностранцы покупают", "для иностранцев"], ["странный"]),
    ("ВНЖ", ["получить ВНЖ"], []),
    ("tarifa plana", ["Tarifa plana продлили"], []),
]


@pytest.mark.parametrize("keyword, hits, misses", KEYWORDS)
def test_keyword_matches_every_form(keyword, hits, misses):
    count = build._keyword_counter([keyword], "ru")
    assert [t for t in hits if not count(t)] == []
    assert [t for t in misses if count(t)] == []


def test_two_forms_of_a_word_count_once():
    assert build._keyword_counter(["ипотека", "ипотеки", "ставка"], "ru")("Ставка по ипотеке") == 2


def test_real_guides_match_russian_stories():
    guides = [a for a in build.load_articles("ru")]
    digest = {"stories": [{"title": "Правительство поднимет взносы автономо", "body": "", "category": "taxes"},
                          {"title": "В Лериде открыли новый мост", "body": "", "category": "news"}]}
    build.attach_guides([digest], guides)
    assert digest["stories"][0]["guide"]["url"].endswith("/articles/autonomo-taxes-spain")
    assert not digest["stories"][1].get("guide")


def test_og_fonts_have_cyrillic():
    """Pillow's built-in fallback font would draw boxes."""
    import og_images
    for bold in (True, False):
        font = og_images._font(bold, 40)
        assert font.getmask("Ж").getbbox() and bytes(font.getmask("Ж")) != bytes(font.getmask("\uffff"))


def test_translator_left_no_placeholders():
    """Fails until the Russian copy is written: every file below still marked TODO ru."""
    files = [ROOT / "lang_ru.py", *(ROOT / "templates" / "calc-copy" / "ru").glob("*.html"),
             *(ROOT / "static" / "js").glob("*.js")]
    todo = [f.relative_to(ROOT).as_posix() for f in files if "TODO ru" in f.read_text(encoding="utf-8").replace('marked "TODO ru"', "")]
    assert not todo, todo
    assert all(lang_ru.REGIONS_IN.values())


def test_category_h1_is_longer_than_the_menu_name(dist):
    """The page H1 comes from the optional CATEGORY_H1; breadcrumbs keep the short name."""
    assert set(lang_ru.CATEGORY_H1) == set(build.CATEGORY_META)
    html = (dist / "ru" / "category" / "work.html").read_text(encoding="utf-8")
    short = build.category_name("work", "ru")
    assert "<h1>Работа в Испании</h1>" in html and short != "Работа в Испании"
    assert f'<span class="crumb-current" aria-current="page">{short}</span>' in html
    english = (dist / "category" / "work.html").read_text(encoding="utf-8")
    assert f"<h1>{build.category_name('work')}</h1>" in english


def test_salary_titles_say_monthly_and_fit(dist):
    for f in (dist / "ru" / "calculators").glob("net-salary-*-euros.html"):
        title = re.search(r"<title>(.*?)</title>", f.read_text(encoding="utf-8")).group(1)
        assert "в месяц на руки" in title and len(title) <= 60, (f.name, len(title), title)


def test_same_wording_in_templates_and_scripts():
    """A string that both the template and the page's script print reads the same."""
    differ = []
    for path in (ROOT / "static" / "js").glob("*-ru.js"):
        for key, value in re.findall(r"^  '((?:\\.|[^'])*)': '((?:\\.|[^'])*)',", path.read_text(encoding="utf-8"), re.M):
            own = lang_ru.STRINGS.get(key.replace("\\'", "'"))
            if isinstance(own, str) and own != value.replace("\\'", "'"):
                differ.append((path.name, key, own, value))
    assert not differ
