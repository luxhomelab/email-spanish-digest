#!/usr/bin/env python3
"""Make the es/ru/de/fr copies of the quiz images that carry English text.

    py tools/localize_quiz_images.py            # write static/img/quiz/<slug>/<lang>/
    py tools/localize_quiz_images.py --sheets D # also one contact sheet per language

The English images are the source. Only the lettering is erased (masked,
refilled from the surrounding paper, re-grained); the drawing is left alone,
including the small newspaper headlines and signs inside it. build.py uses a
localised file whenever it exists. Outputs are committed: run this by hand
after changing the English art, a translation below or a result title.

Result titles come from data/quizzes/<lang>/<slug>.json. Font: Bahnschrift
(Windows), else Liberation Sans Narrow / DejaVu Sans Condensed.
"""

import argparse
import json
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from og_images import _wrap_to_width  # noqa: E402

IMG_DIR = os.path.join(ROOT, "static", "img", "quiz")
AI, LAW = "ai-or-real", "spanish-law-or-myth"

# Law result cards: the line under the title, after the score.
LAW_CARDS = {
    # slug: (score, x where the drawing's frame starts)
    "lawless-guiri": ("0-2/10", 510),
    "petty-offender": ("3-4/10", 454),
    "suspicious-vecino": ("5-6/10", 482),
    "model-citizen": ("7-8/10", 537),
    "honorary-funcionario": ("9-10/10", 548),
}

TEXT = {
    "es": {
        "lawless-guiri": "Creyó en el toque de queda de la paella",
        "petty-offender": "Se sabe las multas de la playa",
        "suspicious-vecino": "Vigila desde el balcón",
        "model-citizen": "Lee todos los tablones",
        "honorary-funcionario": "Sella sus propios papeles",
        # Score badges, one string per line.
        "certified-guiri": ["SUSPENSO"],
        "suspicious-tourist": ["ÍNDICE DE", "AUTENTICIDAD"],
        "half-spanish": ["ÍNDICE DE", "INTEGRACIÓN", "CULTURAL"],
        "almost-spanish": ["ÍNDICE DE", "OLFATO", "CULTURAL"],
        "paella-detector": ["ÍNDICE DE OLFATO CULTURAL", "DETECTOR INTACTO"],
        "bullets": ["Titulares reales", "Bulos de la IA", "Tu personaje"],
        "subline": "10 titulares, 2 minutos",
        "hook": "BULO: ¡LA PAELLA VUELA!",
    },
    "ru": {
        "lawless-guiri": "Поверил в\u00a0комендантский час для\u00a0паэльи",
        "petty-offender": "Знает пляжные штрафы",
        "suspicious-vecino": "Следит с балкона",
        "model-citizen": "Читает все объявления",
        "honorary-funcionario": "Сам себе ставит печати",
        "certified-guiri": ["ПРОВАЛ"],
        "suspicious-tourist": ["ИНДЕКС", "ПОДЛИННОСТИ"],
        "half-spanish": ["ИНДЕКС", "КУЛЬТУРНОЙ", "ИНТЕГРАЦИИ"],
        "almost-spanish": ["ИНДЕКС", "КУЛЬТУРНОГО", "ЧУТЬЯ"],
        "paella-detector": ["ИНДЕКС КУЛЬТУРНОГО ЧУТЬЯ", "ДЕТЕКТОР ИСПРАВЕН"],
        "bullets": ["Настоящие заголовки", "Фейки от ИИ", "Ваш типаж"],
        "subline": "10 заголовков, 2 минуты",
        "hook": "ФЕЙК: ПАЭЛЬЯ УМЕЕТ ЛЕТАТЬ!",
    },
    "de": {
        "lawless-guiri": "Glaubt an die Paella-Sperrstunde",
        "petty-offender": "Kennt die Strand-Bußgelder",
        "suspicious-vecino": "Späht vom Balkon",
        "model-citizen": "Liest jeden Aushang",
        "honorary-funcionario": "Stempelt den eigenen Papierkram",
        "certified-guiri": ["DURCHGEFALLEN"],
        "suspicious-tourist": ["ECHTHEITS-", "WERT"],
        "half-spanish": ["INTEGRATIONS-", "WERT"],
        "almost-spanish": ["KULTUR-", "GESPÜR"],
        "paella-detector": ["KULTURGESPÜR", "DETEKTOR INTAKT"],
        "bullets": ["Echte Schlagzeilen", "KI-Fakes", "Dein Typ"],
        "subline": "10 Schlagzeilen, 2 Minuten",
        "hook": "FAKE NEWS: PAELLA KANN FLIEGEN!",
    },
    "fr": {
        "lawless-guiri": "A cru au couvre-feu de\u00a0la\u00a0paella",
        "petty-offender": "Connaît les amendes de la plage",
        "suspicious-vecino": "Surveille depuis son\u00a0balcon",
        "model-citizen": "Lit tous les avis de\u00a0la\u00a0mairie",
        "honorary-funcionario": "Tamponne ses propres\u00a0papiers",
        "certified-guiri": ["RECALÉ"],
        "suspicious-tourist": ["AUTHENTICITÉ", "À PROUVER"],
        "half-spanish": ["INDICE", "D’INTÉGRATION", "CULTURELLE"],
        "almost-spanish": ["INDICE DE", "FLAIR", "CULTUREL"],
        "paella-detector": ["INDICE DE FLAIR CULTUREL", "DÉTECTEUR INTACT"],
        "bullets": ["Vrais titres", "Inventions de l’IA", "Votre profil"],
        "subline": "10 titres, 2 minutes",
        "hook": "INTOX\u00a0: LA PAELLA VOLE\u00a0!",
    },
}

# --- fonts and lettering ------------------------------------------------------

FONTS = (r"C:\Windows\Fonts\bahnschrift.ttf",
         "/usr/share/fonts/truetype/liberation/LiberationSansNarrow-Bold.ttf",
         r"C:\Windows\Fonts\LiberationSansNarrow-Bold.ttf",
         "/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-Bold.ttf",
         r"C:\Windows\Fonts\DejaVuSansCondensed-Bold.ttf")
SS = 4  # supersampling


def font(size, weight=700, width=75):
    for path in FONTS:
        if os.path.isfile(path):
            f = ImageFont.truetype(path, size)
            if path.endswith("bahnschrift.ttf"):
                f.set_variation_by_axes([weight, width])
            return f
    raise SystemExit("No condensed font found (see FONTS)")


def font_for_cap(cap, **kw):
    """Font whose capital letters are `cap` pixels tall."""
    probe = font(200, **kw).getbbox("H", anchor="ls")
    return font(max(1, round(200 * cap / -probe[1])), **kw)


def width_of(text, cap, squeeze=1.0, tracking=0, **kw):
    return font_for_cap(cap * SS, **kw).getlength(text) * squeeze / SS + tracking * (len(text) - 1)


def fit_cap(lines, cap, max_w, **kw):
    """The largest cap height <= cap at which every line is at most max_w wide."""
    widest = max(width_of(line, cap, **kw) for line in lines)
    return cap if widest <= max_w else cap * max_w / widest


def write(img, text, x, y, cap, color, align="left", angle=0.0, squeeze=1.0,
          tracking=0, grain=0.0, **kw):
    """Draw one line. (x, y) is the middle of the capitals' height at the left
    end or the centre; angle is clockwise degrees."""
    f = font_for_cap(cap * SS, **kw)
    track = tracking * SS / squeeze
    length = f.getlength(text) + track * (len(text) - 1)
    pad = int(cap * SS)
    w, h = int(length) + 2 * pad, int(cap * SS * 2.6)
    mask = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(mask)
    base = h / 2 + cap * SS / 2
    if tracking:
        cx = pad
        for ch in text:
            d.text((cx, base), ch, font=f, fill=255, anchor="ls")
            cx += f.getlength(ch) + track
    else:
        d.text((pad, base), text, font=f, fill=255, anchor="ls")
    mask = mask.resize((max(1, round(w * squeeze / SS)), round(h / SS)), Image.LANCZOS)
    tw, p = length * squeeze / SS, pad * squeeze / SS
    # Canvas centred on the anchor, so rotation keeps the anchor in place.
    half_w = int(tw + p + 4)
    half_h = int(mask.height / 2 + tw * abs(np.sin(np.radians(angle))) + 4)
    canvas = Image.new("L", (2 * half_w, 2 * half_h), 0)
    left = half_w - (tw / 2 if align == "center" else 0) - p
    canvas.paste(mask, (round(left), half_h - mask.height // 2))
    if angle:
        canvas = canvas.rotate(-angle, resample=Image.BICUBIC)
    if grain:  # worn rubber-stamp print
        noise = np.random.default_rng(7).random((canvas.height, canvas.width))
        a = np.asarray(canvas, dtype=np.float32) * (1 - grain * (noise > 0.72))
        canvas = Image.fromarray(a.astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.4))
    img.paste(color, (round(x - half_w), round(y - half_h)), canvas)


def write_arc(img, text, center, radius, mid_deg, cap, color, max_deg):
    """Text along the bottom of a circle; mid_deg is measured from straight
    down, positive to the right. `radius` is the baseline's."""
    while width_of(text, cap, tracking=1, width=87) / radius > np.radians(max_deg):
        cap -= 0.5
    total = width_of(text, cap, tracking=1, width=87)
    done = 0.0
    for i, ch in enumerate(text):
        adv = width_of(ch, cap, width=87)
        theta = np.radians(mid_deg) + (done + adv / 2 - total / 2) / radius
        r = radius - cap / 2
        write(img, ch, center[0] + r * np.sin(theta), center[1] + r * np.cos(theta),
              cap, color, align="center", angle=-np.degrees(theta), grain=0.25, width=87)
        done += adv + 1


# --- erasing ------------------------------------------------------------------

def rect(cx, cy, w, h, angle=0.0):
    c, s = np.cos(np.radians(angle)), np.sin(np.radians(angle))
    return [(cx + dx * c - dy * s, cy + dx * s + dy * c)
            for dx, dy in ((-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2))]


def poly_mask(size, poly):
    m = Image.new("L", size, 0)
    ImageDraw.Draw(m).polygon(poly, fill=255)
    return np.asarray(m) > 0


def ink(img, region, thresh=40, dark_only=False):
    """Pixels of the lettering inside `region`: those far from the region's
    median (paper) colour, or only dark greyish ones (black print)."""
    a = np.asarray(img, dtype=np.float32)
    inside = poly_mask(img.size, region)
    if dark_only:
        return inside & (a.mean(axis=2) < thresh) & (a.max(axis=2) - a.min(axis=2) < 75)
    paper = np.median(a[inside], axis=0)
    return inside & (np.sqrt(((a - paper) ** 2).sum(axis=2)) > thresh)


def erase(img, mask, grow=2, sources=None, seed=1, paper=None):
    """Refill `mask` (grown by `grow` px) from its surroundings and re-grain it.
    `sources` limits which pixels may be copied from (a two-colour background).
    `paper` is a box of clean background whose texture is laid over the fill;
    without it the grain is sampled pixel by pixel."""
    m = Image.fromarray((mask * 255).astype(np.uint8))
    mask = np.asarray(m.filter(ImageFilter.MaxFilter(2 * grow + 1))) > 0
    ys, xs = np.nonzero(mask)
    if not len(ys):
        return img
    y0, y1 = max(ys.min() - 12, 0), min(ys.max() + 13, img.height)
    x0, x1 = max(xs.min() - 12, 0), min(xs.max() + 13, img.width)
    full = np.asarray(img, dtype=np.float32).copy()
    a, hole = full[y0:y1, x0:x1], mask[y0:y1, x0:x1]
    known = ~hole
    if sources is not None:
        known &= sources[y0:y1, x0:x1]
    out, todo = a.copy(), hole.copy()

    def neighbours(v):
        p = np.pad(v, ((1, 1), (1, 1)) + ((0, 0),) * (v.ndim - 2), mode="edge")
        return p[:-2, 1:-1] + p[2:, 1:-1] + p[1:-1, :-2] + p[1:-1, 2:]

    have = known.copy()
    while todo.any():
        count = neighbours(have.astype(np.float32))
        ring = todo & (count > 0)
        if not ring.any():
            break
        total = neighbours(np.where(have[..., None], out, 0))
        out[ring] = total[ring] / count[ring][:, None]
        have |= ring
        todo &= ~ring
    valid = (known | hole).astype(np.float32)
    for _ in range(60):
        total = neighbours(out * valid[..., None])
        count = neighbours(valid)
        out[hole] = total[hole] / np.maximum(count[hole], 1)[:, None]
    # Grain sampled from the untouched paper, so no smooth patch shows.
    blur = np.asarray(Image.fromarray(a.astype(np.uint8)).filter(ImageFilter.GaussianBlur(2)), np.float32)
    residual = (a - blur)[known]
    residual = residual[np.abs(residual).max(axis=1) <= np.percentile(np.abs(residual).max(axis=1), 85)]
    if paper:
        patch = img.crop(paper)
        grain = np.asarray(patch, np.float32) - np.asarray(patch.filter(ImageFilter.GaussianBlur(3)), np.float32)
        reps = (a.shape[0] // grain.shape[0] + 1, a.shape[1] // grain.shape[1] + 1)
        block = np.concatenate([grain, grain[::-1]])
        block = np.concatenate([block, block[:, ::-1]], axis=1)
        out[hole] += np.tile(block, (*reps, 1))[:a.shape[0], :a.shape[1]][hole]
    else:
        rng = np.random.default_rng(seed)
        out[hole] += residual[rng.integers(0, len(residual), int(hole.sum()))] * 0.55
    full[y0:y1, x0:x1] = np.clip(out, 0, 255)
    return Image.fromarray(full.astype(np.uint8))


# --- the images ---------------------------------------------------------------

def source(slug, name):
    return Image.open(os.path.join(IMG_DIR, slug, name)).convert("RGB")


def quiz_text(lang, slug):
    with open(os.path.join(ROOT, "data", "quizzes", lang, f"{slug}.json"), encoding="utf-8") as fh:
        return json.load(fh)


def wrap(text, cap, max_w, max_lines, **kw):
    """(cap height, lines): the largest size at which the words fit."""
    draw = ImageDraw.Draw(Image.new("L", (1, 1)))
    squeeze = kw.pop("squeeze", 1.0)
    while cap > 10:
        lines = _wrap_to_width(draw, text, font_for_cap(cap, **kw), max_w / squeeze)
        if len(lines) <= max_lines and all(width_of(ln, cap, squeeze, **kw) <= max_w for ln in lines):
            return cap, lines
        cap -= 1
    raise ValueError(f"text does not fit: {text!r}")


def law_card(lang, slug):
    img = source(LAW, f"og-quiz-{slug}.jpg")
    score, frame = LAW_CARDS[slug]
    region = [(20, 100), (frame - 12, 100), (frame - 12, 505), (20, 505)]
    letters = ink(img, region, thresh=45)
    ys, xs = np.nonzero(letters)
    left, middle = int(np.percentile(xs, 0.2)), (ys.min() + ys.max()) / 2
    img = erase(img, ink(img, region, thresh=18), grow=6, paper=(24, 12, frame - 24, 92))

    max_w = frame - left - 18
    title = quiz_text(lang, LAW)["results"][slug]["title"].upper()
    caption = f"{score}\u00a0- {TEXT[lang][slug]}"
    t_style, c_style = dict(weight=700, squeeze=0.82), dict(weight=600, squeeze=0.95)
    t_cap, t_lines = wrap(title, 84, max_w, 3 if len(title.split()) > 2 else 2, **t_style)
    c_cap, c_lines = wrap(caption, 33, max_w, 3, **c_style)
    # French accented capitals (MODÈLE) need more room between title lines.
    t_step, c_step, gap = t_cap * (1.4 if lang == "fr" else 1.22), c_cap * 1.52, 34
    height = t_cap + t_step * (len(t_lines) - 1) + gap + c_cap + c_step * (len(c_lines) - 1)
    y = middle - height / 2 + t_cap / 2
    for line in t_lines:
        write(img, line, left, y, t_cap, (190, 87, 61), **t_style)
        y += t_step
    y += gap - t_step + (t_cap + c_cap) / 2
    for line in c_lines:
        write(img, line, left, y, c_cap, (20, 16, 13), **c_style)
        y += c_step
    return img


def erase_boxes(img, boxes, thresh=45, grow=2, paper=None):
    """Erase the English lines: boxes are (cx, cy, w, h, angle)."""
    mask = np.zeros((img.height, img.width), bool)
    for box in boxes:
        mask |= ink(img, rect(*box), thresh)
    return erase(img, mask, grow=grow, paper=paper)


def ai_card(lang, slug):
    img = source(AI, f"og-quiz-{slug}.jpg")
    lines = TEXT[lang][slug]
    if slug == "certified-guiri":
        yy, xx = np.mgrid[0:img.height, 0:img.width]
        radius = np.hypot(xx - 1051, yy - 112)
        turn = np.degrees(np.arctan2(xx - 1051, yy - 112))
        band = (radius > 66) & (radius < 93) & (turn > -31) & (turn < 53)
        rgb = np.asarray(img, dtype=np.float32)
        letters = band & (np.sqrt(((rgb - np.median(rgb[band], axis=0)) ** 2).sum(axis=2)) > 26)
        grown = Image.fromarray((letters * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(7))
        img = erase(img, (np.asarray(grown) > 0) & (radius < 93.5), grow=0,
                    sources=radius < 93.5, paper=(1008, 144, 1024, 160))
        write_arc(img, lines[0], (1051, 112), 89, 12, 18, (184, 52, 40), max_deg=76)
        return img
    if slug == "suspicious-tourist":
        img = erase_boxes(img, [(1069, 153.5, 103, 20, 0), (1069, 172, 52, 20, 0)], thresh=38)
        cap = min(fit_cap(lines[:1], 15, 96), fit_cap(lines[1:], 15, 82))
        ys = (153, 169.5)
        if lang == "fr":  # keep the accent of "À" clear of the line above
            cap, ys = min(cap, 13), (151.5, 171.5)
        for line, y in zip(lines, ys):
            write(img, line, 1070, y + 1, cap, (112, 22, 18), align="center")
            write(img, line, 1069, y, cap, (250, 215, 150), align="center")
        return img
    if slug in ("half-spanish", "almost-spanish"):
        if slug == "half-spanish":
            boxes = [(1056.5, 138, 108, 21, 6), (1056.5, 161, 134, 25, 6), (1053.5, 184, 76, 25, 6)]
            anchor, color, widths = (1056, 160.5), (128, 30, 26), (112, 136, 100)
            paper = (1024, 36, 1040, 52)
        else:
            boxes = [(1058, 147, 114, 21, 6), (1056.5, 171, 100, 26, 6), (1055, 193.5, 78, 25, 6)]
            anchor, color, widths = (1056, 170), (150, 44, 30), (116, 128, 92)
            paper = (1012, 112, 1028, 128)
        img = erase_boxes(img, boxes, thresh=28, grow=2, paper=paper)
        if len(lines) == 2:  # centred in the three-line space
            widths = widths[:2] if slug == "almost-spanish" else (widths[1], widths[1])
        cap = min(fit_cap([line], 17, w) for line, w in zip(lines, widths))
        for i, line in enumerate(lines):
            off = (i - (len(lines) - 1) / 2) * 23.5
            write(img, line, anchor[0] - off * np.sin(np.radians(6)), anchor[1] + off * np.cos(np.radians(6)),
                  cap, color, align="center", angle=6, grain=0.3)
        return img
    # paella-detector: yellow band above, red below; refill each from its own side.
    yy, xx = np.mgrid[0:img.height, 0:img.width]
    edge = 162.5 + (xx - 939) * (19.0 / 171)
    for box, side in (((1020, 157.5, 158, 20, 6.1), yy < edge - 1), ((1018, 186.5, 118, 21, 5.8), yy > edge + 1)):
        img = erase(img, ink(img, rect(*box), 60) & side, grow=2, sources=side)
    styles = ((1020.5, 157.5, 154, (108, 20, 14), 0.2), (1018, 186, 130, (70, 4, 2), 0.0))
    for line, (x, y, w, color, grain) in zip(lines, styles):
        write(img, line, x, y, fit_cap([line], 14.5, w), color, align="center", angle=6, grain=grain)
    return img


def cover(lang):
    img = source(AI, "quiz-cover.jpg")
    region = [(40, 40), (680, 40), (680, 335), (40, 335)]
    bottom = [(60, 372), (500, 372), (500, 520), (60, 520)]
    for r in (region, bottom):
        img = erase(img, ink(img, r, 7), grow=4)
    module = __import__(f"lang_{lang}")
    text = TEXT[lang]
    write(img, module.STRINGS["SPAIN DAILY"], 66, 76, 24, (164, 34, 36), tracking=7, width=100)
    title = quiz_text(lang, AI)["title"].replace(" ИИ?", "\u00a0ИИ?")
    cap, lines = wrap(title, 50, 615, 3, weight=700, width=87)
    step = cap * 1.42
    sub_cap = fit_cap([text["subline"]], 27, 600, weight=350, width=87)
    # The block must sit between the kicker (ends ~90) and the divider (~340).
    while True:
        height = cap + step * (len(lines) - 1) + 30 + sub_cap
        if height <= 192:
            break
        cap, lines = wrap(title, cap - 1, 615, 3, weight=700, width=87)
        step = cap * 1.42
    y = 214 - height / 2 + cap / 2
    for line in lines:
        write(img, line, 64, y, cap, (18, 20, 28), weight=700, width=87)
        y += step
    y += -step + cap / 2 + 30 + sub_cap / 2
    write(img, text["subline"], 64, y, sub_cap, (32, 33, 40), weight=350, width=87)
    d = ImageDraw.Draw(img)
    for i, bullet in enumerate(text["bullets"]):
        y = 401 + i * 44.5
        d.ellipse([75, y - 5, 85, y + 5], fill=(24, 25, 32))
        write(img, bullet, 101, y, fit_cap([bullet], 22, 540, weight=350, width=87), (32, 33, 40),
              weight=350, width=87)
    return img


def hook(lang):
    img = source(AI, "quiz-hook.jpg")
    angle = 19.4  # the headline runs up to the right
    band = rect(643, 309.5, 338, 37, -angle)
    img = erase(img, ink(img, band, 185, dark_only=True), grow=2)
    line = TEXT[lang]["hook"]
    cap = fit_cap([line], 26, 326, weight=700)
    write(img, line, 643, 309.5, cap, (27, 28, 38), align="center", angle=-angle, weight=700)
    return img


def fix_english():
    """One-off: the English art read "Watches from from the balcony". Erases
    the first "from" (at the end of line 1); does nothing once it is gone."""
    path = os.path.join(IMG_DIR, LAW, "og-quiz-suspicious-vecino.jpg")
    img = source(LAW, "og-quiz-suspicious-vecino.jpg")
    letters = ink(img, [(311, 374), (400, 374), (400, 430), (311, 430)], thresh=18)
    if letters.sum() > 200:
        erase(img, letters, grow=5, paper=(24, 12, 450, 92)).save(path, quality=85, optimize=True, progressive=True)


def images(lang):
    """(slug, file name, image) for every localised picture."""
    for slug in LAW_CARDS:
        yield LAW, f"og-quiz-{slug}.jpg", law_card(lang, slug)
    for slug in ("certified-guiri", "suspicious-tourist", "half-spanish", "almost-spanish", "paella-detector"):
        yield AI, f"og-quiz-{slug}.jpg", ai_card(lang, slug)
    yield AI, "quiz-cover.jpg", cover(lang)
    yield AI, "quiz-hook.jpg", hook(lang)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--sheets", help="directory for one contact sheet per language")
    args = ap.parse_args()
    fix_english()
    for lang in TEXT:
        made = []
        for slug, name, img in images(lang):
            out = os.path.join(IMG_DIR, slug, lang, name)
            os.makedirs(os.path.dirname(out), exist_ok=True)
            img.save(out, quality=85, optimize=True, progressive=True)
            made.append(out)
            print(f"{os.path.relpath(out, ROOT)}  {os.path.getsize(out) // 1024} KB")
        if args.sheets:
            os.makedirs(args.sheets, exist_ok=True)
            sheet = Image.new("RGB", (1800, 4 * 405), "white")
            for i, path in enumerate(made):
                thumb = Image.open(path)
                thumb.thumbnail((600, 405))
                sheet.paste(thumb, (i % 3 * 600, i // 3 * 405))
            sheet.save(os.path.join(args.sheets, f"sheet-{lang}.png"))


if __name__ == "__main__":
    main()
