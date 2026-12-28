"""The default share card (home, subscribe, /ru/t) has no stories, so it must not count any."""
import pytest

import build
import og_images


@pytest.mark.parametrize("lang, summary", [
    ("en", "5-minute read"),
    ("es", "5 minutos de lectura"),
    ("ru", "5 минут чтения"),
    ("de", "5 Minuten Lesezeit"),
    ("fr", "5 minutes de lecture"),
])
def test_default_card_summary_has_no_story_count(monkeypatch, lang, summary):
    drawn = []
    real_text = og_images.ImageDraw.ImageDraw.text

    def spy(self, xy, text, *args, **kwargs):
        drawn.append(text)
        return real_text(self, xy, text, *args, **kwargs)

    monkeypatch.setattr(og_images.ImageDraw.ImageDraw, "text", spy)
    if lang == "en":
        og_images.render_default_card()
    else:
        og_images.render_default_card(build.og_text(lang))
    assert summary in drawn
