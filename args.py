import argparse


parser = argparse.ArgumentParser(description="this script searches the most common key skills in hh.ru vacancies")
parser.add_argument('--query', '-q', type=str, nargs='+', default=["инженер технической поддержки"],
                    help="vacancy titles separated by commas, each is searched separately")
parser.add_argument('--area', type=int, help="region id: 113 Russia, 1 Moscow, see api.hh.ru/areas (all regions if not set)")
parser.add_argument('--limit', '-n', type=int, default=100, help="number of vacancies per title")
parser.add_argument('--sleep', type=float, default=0.5, help="delay between requests (seconds)")
args = parser.parse_args()
args.query = [title.strip() for title in " ".join(args.query).split(",") if title.strip()]