import html
import json
import re
import time

import requests


# api.hh.ru answers 403 to requests without an app token,
# so data is taken from the state json embedded in hh.ru pages
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 '
                  '(KHTML, like Gecko) Chrome/131.0 Safari/537.36',
}
STATE_RE = re.compile(r'<template[^>]*id="HH-Lux-InitialState"[^>]*>(.*?)</template>', re.S)

session = requests.Session()
session.headers.update(HEADERS)


def _get_state(url, params=None):
    resp = session.get(url, params=params)
    if not resp.ok:
        raise SystemExit(f"[!] {resp.status_code} {resp.url}")
    m = STATE_RE.search(resp.text)
    if not m:
        raise SystemExit(f"[!] no page state at {resp.url} (captcha or layout change?)")
    return json.loads(html.unescape(m.group(1)))


def get_vacancy_ids(query, area, limit, sleep_time):
    ids = []
    per_page = min(limit, 100)
    page = 0
    while len(ids) < limit:
        url = "https://hh.ru/search/vacancy"
        params = {
            'text': query,
            'area': area,
            'items_on_page': per_page,
            'page': page
        }
        items = _get_state(url, params).get('vacancySearchResult', {}).get('vacancies', [])
        ids.extend(v['vacancyId'] for v in items if not v.get('@isAdv') and v['vacancyId'] not in ids)
        time.sleep(sleep_time)
        if len(items) < per_page:
            break
        page += 1
    return ids[:limit]


def get_key_skills(ids, sleep_time):
    key_skills = []
    for vid in ids:
        url = f"https://hh.ru/vacancy/{vid}"
        vacancy = _get_state(url).get('vacancyView', {}).get('vacancyFull', {}).get('vacancy', {})
        key_skills.extend(sk.lower() for sk in vacancy.get('keySkills') or [])
        time.sleep(sleep_time)
    return key_skills
