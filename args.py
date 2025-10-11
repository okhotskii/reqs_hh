import argparse


parser = argparse.ArgumentParser(description="this script searches the most common key skills in hh.ru vacancies")
parser.add_argument('--query', '-q', type=str, default="инженер технической поддержки", help="query text")
parser.add_argument('--area', type=int, default=113, help="region id")
parser.add_argument('--pages', type=int, default=1, help="number of pages")
parser.add_argument('--per_page', type=int, default=100, help="vacancies per page (100 at max)")
parser.add_argument('--sleep', type=float, default=0.25, help="delay between requests (seconds)")
args = parser.parse_args()