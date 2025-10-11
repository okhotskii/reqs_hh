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

def analyze_vacancies(ids, sleep_time):
    key_skills = []
    requirements_words = []
    for vid in ids:
        url = f"https://api.hh.ru/vacancies/{vid}"
        resp = requests.get(url)
        v = resp.json()
        # Ключевые навыки из отдельного поля
        key_skills.extend([sk['name'].lower() for sk in v.get('key_skills', [])])
        # Требования из описания (text + requirements)
        req_text = v.get("description", "") + " " + (v.get("requirement", "") or "")
        req_text = req_text.replace('<highlighttext>', '').replace('</highlighttext>', '')
        requirements_words.extend([w for w in req_text.lower().split() if len(w) > 2])
        time.sleep(sleep_time)
    return key_skills, requirements_words