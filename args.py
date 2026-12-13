import argparse


parser = argparse.ArgumentParser(description="this script searches the most common key skills in hh.ru vacancies")
parser.add_argument('--query', '-q', type=str, nargs='+', default=["инженер технической поддержки"],
                    help="one or several vacancy titles, each is searched separately")
parser.add_argument('--anywhere', action='store_true',
                    help="search in vacancy descriptions too, not only in titles")
parser.add_argument('--area', type=int, default=113, help="region id")
parser.add_argument('--pages', type=int, default=1, help="number of pages per title")
parser.add_argument('--per_page', type=int, default=100, help="vacancies per page (100 at max)")
parser.add_argument('--sleep', type=float, default=0.5, help="delay between requests (seconds)")
args = parser.parse_args()