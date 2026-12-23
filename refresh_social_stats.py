#!/usr/bin/env python3
"""
Spain News EN — Social Proof Refresh

Refreshes data/social_stats.json in the site repo before each digest deploy,
so spanified.com always shows fresh follower counts. The file holds one block
per site language: {"en": {"threads": 4867, "reddit": 4200}, "es": ..., "ru": ...}.

Sources:
- Threads en, es: official Insights API (metric=followers_count), exact, with
  the THREADS_EN_* / THREADS_ES_* credentials the pipeline already has.
- Threads ru: the public profile page. The pipeline has no credentials for that
  account, and the page rounds counts over 1,000 ("4.1K").
- Telegram ru: the public t.me channel page, exact.
- Reddit: STATIC by owner decision (2026-09-22). This server's datacenter
  IP is blocked by Reddit with 403 on every endpoint (verified repeatedly),
  so live fetching is pointless — the values are set manually in the JSON
  and never auto-updated.

A source that fails keeps its previous value.

Usage:
    python3 refresh_social_stats.py --site /path/to/email-spanish-digest

Environment:
    THREADS_EN_USER_ID / THREADS_EN_ACCESS_TOKEN  (Threads insights)
    THREADS_ES_USER_ID / THREADS_ES_ACCESS_TOKEN
"""

import argparse
import json
import os
import re
import sys
import urllib.request

UA = "Mozilla/5.0 (compatible; SpainDaily-stats/1.0)"


def merge_stats(old, fetched):
    """Old stats updated with the fetched {lang: {network: count}}; a None
    count keeps the previous value, and so does anything not fetched (Reddit)."""
    out = {lang: dict(counts) for lang, counts in old.items()}
    for lang, counts in fetched.items():
        out.setdefault(lang, {}).update({k: v for k, v in counts.items() if v is not None})
    return out


def _get(url, timeout=15):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8")


def _fetch(name, url, parse):
    """parse(body of url), or None (logged) when the source fails."""
    try:
        count = parse(_get(url))
    except Exception as e:
        print(f"{name}: failed: {e}", file=sys.stderr)
        return None
    if count is None:
        print(f"{name}: no follower count in the response", file=sys.stderr)
    return count


def fetch_threads_insights(prefix):
    """Exact count from the official Insights API; prefix is THREADS_EN / THREADS_ES."""
    uid = os.environ.get(f"{prefix}_USER_ID", "")
    token = os.environ.get(f"{prefix}_ACCESS_TOKEN", "")
    if not uid or not token:
        print(f"{prefix}: no {prefix}_USER_ID/ACCESS_TOKEN", file=sys.stderr)
        return None
    return _fetch(prefix, f"https://graph.threads.net/v1.0/{uid}/threads_insights"
                          f"?metric=followers_count&period=day&access_token={token}",
                  lambda body: parse_threads_insights(json.loads(body)))


def parse_threads_insights(payload):
    """Extract followers_count.value from Insights response; None if absent."""
    for row in payload.get("data", []):
        if row.get("name") == "followers_count":
            tv = row.get("total_value") or {}
            if "value" in tv:
                return int(tv["value"])
    return None


def parse_threads_profile(html):
    """Count from a public profile's description: '382 Followers', '4.1K Followers'."""
    m = re.search(r'og:description" content="([\d.,]+)([KM]?) Followers', html)
    if not m:
        return None
    return round(float(m[1].replace(",", "")) * {"": 1, "K": 1_000, "M": 1_000_000}[m[2]])


def parse_telegram_channel(html):
    """Count from a t.me channel page: '334 subscribers', '1 234 subscribers'."""
    m = re.search(r'tgme_page_extra">\s*(\d[\d\s]*?)\s*subscribers?\b', html)
    return int(re.sub(r"\s", "", m[1])) if m else None


def fetch_all():
    return {
        "en": {"threads": fetch_threads_insights("THREADS_EN")},
        "es": {"threads": fetch_threads_insights("THREADS_ES")},
        "ru": {
            "threads": _fetch("threads ru", "https://www.threads.com/@glavnoe_es", parse_threads_profile),
            "telegram": _fetch("telegram ru", "https://t.me/Glavnoe_ES", parse_telegram_channel),
        },
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--site", required=True,
                    help="path to the email-spanish-digest repo checkout")
    args = ap.parse_args()

    target = os.path.join(args.site, "data", "social_stats.json")
    # Must exist and parse: the hand-kept Reddit values live only there.
    with open(target, encoding="utf-8") as fh:
        old = json.load(fh)
    merged = merge_stats(old, fetch_all())
    changed = merged != old
    if changed:
        with open(target, "w", encoding="utf-8") as fh:
            json.dump(merged, fh, indent=2)
            fh.write("\n")
    print(f"social_stats: {json.dumps(merged)} ({'updated' if changed else 'unchanged'})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
