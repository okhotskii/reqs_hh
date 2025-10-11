import collections

from args import args
from service import get_vacancy_ids, analyze_vacancies


if __name__ == "__main__":
    print(f"[i] Поиск вакансий: '{args.query}', регион: {args.area}, страниц: {args.pages}")
    ids = get_vacancy_ids(args.query, args.area, args.pages, args.per_page, args.sleep)
    print(f"[i] Получено id {len(ids)} вакансий")
    key_skills, requirements_words = analyze_vacancies(ids, args.sleep)
    print("\n--- ТОП НАВЫКИ ---")
    for skill, count in collections.Counter(key_skills).most_common(30):
        print(f"{skill}: {count}")
