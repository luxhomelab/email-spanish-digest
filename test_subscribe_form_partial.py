import argparse
import uuid

import jinja2
import pytest

import build


def _render(**params):
    env = jinja2.Environment(loader=jinja2.FileSystemLoader(build.TEMPLATES_DIR), autoescape=True)
    build.register_i18n(env)
    env.globals.update(site_url=build.SITE_URL, turnstile_enabled=False,
                       listmonk_form_action="/x", listmonk_list_uuids={"en": "u", "es": "u-es", "ru": "u-ru", "de": "u-de", "fr": "u-fr"})
    return env.get_template("partials/subscribe-form.html").render(**params)


def test_lang_defaults_to_english():
    assert '<input type="hidden" name="lang" value="en">' in _render()


def test_lang_can_be_overridden():
    assert '<input type="hidden" name="lang" value="ru">' in _render(lang="ru")


def test_lang_falls_back_to_page_lang():
    html = _render(page_lang="es")
    assert '<input type="hidden" name="lang" value="es">' in html


def test_spanish_form_copy():
    html = _render(lang="es")
    assert "Acepto recibir España al Día" in html
    assert 'placeholder="tu@email.com"' in html
    assert "I agree" not in html and "Email address" not in html


def test_english_form_copy_unchanged():
    html = _render()
    assert "I agree to receive Spain Daily" in html
    assert "Acepto" not in html


def test_list_uuid_per_language():
    assert '<input type="hidden" name="l" value="u">' in _render()
    assert '<input type="hidden" name="l" value="u-es">' in _render(lang="es")
    assert '<input type="hidden" name="l" value="u-es">' in _render(page_lang="es")


def test_russian_form_posts_to_the_russian_list():
    html = _render(page_lang="ru")
    assert '<input type="hidden" name="l" value="u-ru">' in html
    assert f'name="next" value="{build.SITE_URL}/ru/confirm"' in html
    assert 'href="/ru/privacy"' in html and 'href="/ru/terms"' in html


def _args(**kw):
    unset = {"list_uuid": None, **{f"{lang}_list_uuid": None for lang in build.TWIN_LANGS}}
    return argparse.Namespace(**{**unset, "listmonk": "prod", **kw})


def test_es_list_uuid_per_mode():
    assert build.listmonk_list_uuid(_args(), "es") == "dc4801f8-3282-46e2-bbf9-488baff41312"
    assert build.listmonk_list_uuid(_args(listmonk="local"), "es") == "cc400145-5ebe-4a7c-98e1-b0a336250224"
    assert build.listmonk_list_uuid(_args(es_list_uuid="x"), "es") == "x"


def test_prod_list_uuids_are_valid_and_distinct():
    uuids = [build.listmonk_list_uuid(_args(), lang) for lang in build.LANGS]
    for value in uuids:
        assert str(uuid.UUID(value)) == value
    assert len(set(uuids)) == len(build.LANGS)


@pytest.mark.parametrize("mode", ["prod", "local"])
def test_a_missing_list_never_falls_back_to_another_language(mode, monkeypatch):
    import dataclasses
    monkeypatch.setitem(build.LANGS, "ru", dataclasses.replace(build.LANGS["ru"], list_uuids=("", "")))
    assert build.listmonk_list_uuid(_args(listmonk=mode), "ru") == ""
    assert build.listmonk_list_uuid(_args(listmonk=mode, ru_list_uuid="x"), "ru") == "x"
