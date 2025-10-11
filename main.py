import collections

from args import args
from service import get_vacancy_ids, analyze_vacancies


if __name__ == "__main__":
    print(f"[i] seearching vacancies by query: '{args.query}', region: {args.area}")
    ids = get_vacancy_ids(args.query, args.area, args.pages, args.per_page, args.sleep)
    print(f"[i] fetched {len(ids)} vacancies id's")
    key_skills, requirements_words = analyze_vacancies(ids, args.sleep)
    print("\n--- key skills ---")
    for skill, count in collections.Counter(key_skills).most_common(30):
        print(f"{skill}: {count}")
