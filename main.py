import collections

from args import args
from service import get_vacancy_ids, get_key_skills


if __name__ == "__main__":
    ids = []
    for query in args.query:
        print(f"[i] searching vacancies by query: '{query}', region: {args.area}")
        text = query if args.anywhere else f"NAME:({query})"
        found = get_vacancy_ids(text, args.area, args.pages, args.per_page, args.sleep)
        new = [vid for vid in found if vid not in ids]
        ids.extend(new)
        print(f"[i] fetched {len(found)} vacancies id's, {len(new)} new")
    print(f"[i] {len(ids)} unique vacancies in total")
    print(f"[i] collecting key skills, will take ~ {args.sleep * len(ids):.1f}s")
    key_skills = get_key_skills(ids, args.sleep)
    print("\n--- key skills ---")
    for skill, count in collections.Counter(key_skills).most_common(30):
        print(f"{skill}: {count}")
