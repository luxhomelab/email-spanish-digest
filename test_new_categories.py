"""Culture, Science & nature and Around Spain: the topics the pipeline added in January 2027.
Its digests fail the deploy when the site does not know their categories."""

from pathlib import Path

import pytest

import build

NEW = ("culture", "science", "regions")


@pytest.mark.parametrize("slug", NEW)
def test_every_language_knows_the_category(slug):
    assert slug in build.CATEGORY_EMOJI
    assert build.CATEGORY_META[slug] and build.CATEGORY_DESCRIPTIONS[slug]
    english = build.category_name(slug)
    for lang in build.TWIN_LANGS:
        copy = build.LANGS[lang].copy
        assert english in copy.STRINGS, lang
        assert copy.CATEGORY_META[slug] and copy.CATEGORY_DESCRIPTIONS[slug], lang
        assert not hasattr(copy, "CATEGORY_H1") or copy.CATEGORY_H1[slug], lang


def test_names():
    assert [build.category_name(s) for s in NEW] == ["Culture", "Science & nature", "Around Spain"]
    assert build.category_name("taxes") == "Taxes" and build.category_name("") == "News"


def test_mid_sentence_keeps_the_country_name():
    names = {lang: build.LANGS[lang].mid_sentence(build.category_name("regions", lang)) for lang in ("en", "es", "fr", "ru")}
    assert names == {"en": "around Spain", "es": "por España", "fr": "à travers l’Espagne", "ru": "по Испании"}


def test_home_links_only_topics_with_a_page():
    """A category has no page before its first story."""
    digests = [{"date": "2027-01-02", "date_display": "", "stories": [{"category": "culture"}]}]
    assert [t["slug"] for t in build.home_topics(digests)] == ["culture"]


def test_digest_page_shows_the_name():
    for name in ("digest.html", "article.html"):
        text = (Path(build.SCRIPT_DIR) / "templates" / name).read_text(encoding="utf-8")
        assert "capitalize" not in text
