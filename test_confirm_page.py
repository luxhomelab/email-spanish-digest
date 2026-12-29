import os

import pytest

import build


@pytest.mark.parametrize("lang", ["", "es", "ru", "de", "fr"])
def test_confirm_page_has_every_hook_confirm_js_uses(lang):
    path = os.path.join(build.SCRIPT_DIR, "templates", lang, "confirm.html")
    with open(path, encoding="utf-8") as fh:
        html = fh.read()
    for hook in ("data-confirm-to hidden", "data-confirm-email", "data-open-mail", "data-mail-name",
                 "/static/js/confirm.js"):
        assert html.count(hook) == 1, hook
