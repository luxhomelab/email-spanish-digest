"""Quiz pictures with text have es/ru/de copies, and each language's pages use
its own (tools/localize_quiz_images.py makes them, build.quiz_image picks)."""

import json
import os
import re
import subprocess
import sys

import pytest
from PIL import Image

import build

ROOT = os.path.dirname(os.path.abspath(__file__))
SHARED = {("spanish-law-or-myth", "quiz-cover.jpg"), ("spanish-law-or-myth", "quiz-hook.jpg")}  # no text
IMG = re.compile(r"/static/img/quiz/[A-Za-z0-9./_-]+\.jpg")


def names(slug):
    quiz = next(q for q in build.load_quizzes() if q["slug"] == slug)
    return [f"og-quiz-{r['slug']}.jpg" for r in quiz["results"]] + ["quiz-cover.jpg", "quiz-hook.jpg"]


SLUGS = [q["slug"] for q in build.load_quizzes()]


@pytest.fixture(scope="module")
def dist(tmp_path_factory):
    out = tmp_path_factory.mktemp("dist")
    subprocess.run([sys.executable, os.path.join(ROOT, "build.py"), "--out", str(out)],
                   check=True, capture_output=True, env=dict(os.environ, PYTHONUTF8="1"))
    return out


@pytest.mark.parametrize("lang", build.TWIN_LANGS)
@pytest.mark.parametrize("slug", SLUGS)
def test_every_picture_with_text_has_a_copy_of_the_same_size(slug, lang):
    for name in names(slug):
        english = os.path.join(ROOT, "static", "img", "quiz", slug, name)
        localised = os.path.join(ROOT, "static", "img", "quiz", slug, lang, name)
        if (slug, name) in SHARED:
            assert build.quiz_image(lang, slug, name) == f"/static/img/quiz/{slug}/{name}"
            continue
        assert build.quiz_image(lang, slug, name) == f"/static/img/quiz/{slug}/{lang}/{name}"
        assert Image.open(localised).size == Image.open(english).size, localised


def test_english_uses_the_english_art():
    assert build.quiz_image("en", "ai-or-real", "quiz-hook.jpg") == "/static/img/quiz/ai-or-real/quiz-hook.jpg"


@pytest.mark.parametrize("lang", ["en", *build.TWIN_LANGS])
@pytest.mark.parametrize("slug", SLUGS)
def test_quiz_pages_use_their_language(dist, slug, lang):
    prefix = "" if lang == "en" else f"{lang}/"
    results = [n[len("og-quiz-"):-len(".jpg")] for n in names(slug) if n.startswith("og-")]
    pages = [f"quiz/{slug}.html", f"quiz/{slug}-success.html"] + [f"quiz/{slug}-result-{r}.html" for r in results]
    for rel in pages:
        html = (dist / prefix / rel).read_text(encoding="utf-8")
        # "${...}" paths are the JS fallback, which IMG does not match.
        found = IMG.findall(html)
        assert found, rel
        for path in found:
            picture_slug, name = path.split("/")[4], path.split("/")[-1]
            assert path == build.quiz_image(lang, picture_slug, name), (rel, path)
            assert (dist / path.lstrip("/")).is_file(), (rel, path)
    # What quiz.js and the success page show after a game.
    html = (dist / prefix / f"quiz/{slug}.html").read_text(encoding="utf-8")
    data = json.loads(re.search(r'<script id="quiz-data" type="application/json">(.*?)</script>', html, re.S).group(1))
    for result in data["results"]:
        expected = None if lang == "en" else f"/static/img/quiz/{slug}/{lang}/og-quiz-{result['slug']}.jpg"
        assert result.get("image") == expected


@pytest.mark.parametrize("lang", build.TWIN_LANGS)
def test_home_cards_use_their_language(dist, lang):
    html = (dist / lang / "index.html").read_text(encoding="utf-8")
    assert f"/static/img/quiz/ai-or-real/{lang}/quiz-hook.jpg" in html
    assert "/static/img/quiz/ai-or-real/quiz-" not in html
