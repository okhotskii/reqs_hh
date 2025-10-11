import requests
import time


def get_vacancy_ids(query, area, pages, per_page, sleep_time):
    ids = []
    for page in range(pages):
        url = "https://api.hh.ru/vacancies"
        params = {
            'text': query,
            'area': area,
            'per_page': per_page,
            'page': page
        }
        resp = requests.get(url, params=params)
        items = resp.json().get("items", [])
        ids.extend([v['id'] for v in items])
        time.sleep(sleep_time)
        if not items:
            break
    return ids


def get_key_skills(ids, sleep_time):
    key_skills = []
    for vid in ids:
        url = f"https://api.hh.ru/vacancies/{vid}"
        resp = requests.get(url)
        json = resp.json()
        key_skills.extend([sk['name'].lower() for sk in json.get('key_skills', [])])
        time.sleep(sleep_time)
    return key_skills