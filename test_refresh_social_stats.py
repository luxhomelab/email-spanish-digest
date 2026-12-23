"""refresh_social_stats.py (follower counts per language) and the blocks that show them."""
import json
import sys

import pytest

import build
import lang_es
import refresh_social_stats as rss
from test_es_pages import _env

STATS = {"en": {"threads": 4212, "reddit": 1100}, "es": {"threads": 382, "reddit": 100},
         "ru": {"threads": 4100, "telegram": 334}}


def test_merge_updates_fetched_and_keeps_the_rest():
    merged = rss.merge_stats(STATS, {"en": {"threads": 4220}, "es": {"threads": None},
                                     "ru": {"threads": None, "telegram": 340}})
    assert merged == {"en": {"threads": 4220, "reddit": 1100}, "es": {"threads": 382, "reddit": 100},
                      "ru": {"threads": 4100, "telegram": 340}}


def test_reddit_is_never_fetched(monkeypatch):
    # 2026-09-22: no point polling Reddit from a 403-blocked datacenter IP.
    urls = []
    monkeypatch.setattr(rss, "_get", lambda url: urls.append(url) or "{}")
    for name in ("THREADS_EN", "THREADS_ES"):
        monkeypatch.setenv(f"{name}_USER_ID", name)
        monkeypatch.setenv(f"{name}_ACCESS_TOKEN", "t")
    fetched = rss.fetch_all()
    assert len(urls) == 4 and not any("reddit" in u for u in urls)
    assert all("reddit" not in counts for counts in fetched.values())


def test_main_survives_failing_sources(tmp_path, monkeypatch):
    def fail(url):
        raise OSError("blocked")
    monkeypatch.setattr(rss, "_get", fail)
    monkeypatch.setattr(sys, "argv", ["x", "--site", str(tmp_path)])
    path = tmp_path / "data" / "social_stats.json"
    path.parent.mkdir()
    path.write_text(json.dumps(STATS), encoding="utf-8")
    assert rss.main() == 0
    assert json.loads(path.read_text(encoding="utf-8")) == STATS


@pytest.mark.parametrize("payload, count", [
    ({"data": [{"name": "followers_count", "total_value": {"value": 4194}}]}, 4194),
    ({"data": [{"name": "likes", "total_value": {"value": 3}}]}, None),
    ({"data": []}, None),
])
def test_parse_threads_insights(payload, count):
    assert rss.parse_threads_insights(payload) == count


@pytest.mark.parametrize("text, count", [
    ("382 Followers", 382), ("4.1K Followers", 4100), ("12K Followers", 12000), ("1,234 Followers", 1234),
    ("Log in to see", None),
])
def test_parse_threads_profile(text, count):
    html = f'<meta property="og:description" content="{text} &#x2022; 213 Threads">'
    assert rss.parse_threads_profile(html) == count


@pytest.mark.parametrize("text, count", [
    ("334 subscribers", 334), ("1 234 subscribers", 1234), ("1\u00a0234 subscribers", 1234),
    ("1 subscriber", 1), ("@Glavnoe_ES", None),
])
def test_parse_telegram_channel(text, count):
    assert rss.parse_telegram_channel(f'<div class="tgme_page_extra">{text}</div>') == count


@pytest.mark.parametrize("lang, expected", [
    ("en", ["5,312 people follow", ">4,212<", ">1,100<", build.SOCIALS["en"]["reddit"]]),
    ("es", ["Más de 480 personas siguen", ">382<", ">100+<", build.SOCIALS["es"]["reddit"]]),
    ("ru", ["Около 4\u00a0400 человек", ">4,1 тыс.<", ">334<", build.SOCIALS["ru"]["telegram"]]),
])
def test_subscribe_page_shows_its_own_accounts(lang, expected, monkeypatch):
    monkeypatch.setattr(build, "load_social_stats", lambda: STATS)
    name = "subscribe.html" if lang == "en" else f"{lang}/subscribe.html"
    html = _env().get_template(name).render(page_lang=lang, proof={"testimonials": []}, faq=lang_es.SUBSCRIBE_FAQ_ITEMS)
    section = html.split('<section class="sub-social"')[1].split("</section>")[0]
    for text in [*expected, build.SOCIALS[lang]["threads"]]:
        assert text in section
    assert section.count("<path ") == 2
