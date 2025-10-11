import argparse


parser = argparse.ArgumentParser(description="Сбор популярных требований из вакансий hh.ru")
parser.add_argument('--query', type=str, default="инженер технической поддержки", help="Текст запроса")
parser.add_argument('--area', type=int, default=113, help="ID региона поиска (Москва=1)")
parser.add_argument('--pages', type=int, default=5, help="Количество страниц (по 100 вакансий на страницу)")
parser.add_argument('--per_page', type=int, default=100, help="Вакансий на страницу (max=100)")
parser.add_argument('--sleep', type=float, default=0.25, help="Пауза между запросами (секунды)")
args = parser.parse_args()