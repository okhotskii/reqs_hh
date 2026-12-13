## clone & run

> [!IMPORTANT]
> you have to have uv installed to run the script with these commands

```
git clone https://github.com/okhotskii/reqs_hh.git
cd reqs_hh
uv run main.py -q "test query"
```

`uv run` creates the virtual environment and installs dependencies on the first run.

### with activated venv

Windows (PowerShell):
```
uv sync
.venv\Scripts\Activate.ps1
python main.py -q "test query"
```

Windows (cmd):
```
uv sync
.venv\Scripts\activate.bat
python main.py -q "test query"
```

Linux & MacOS:
```
uv sync
source .venv/bin/activate
python main.py -q "test query"
```

## options

```
uv run main.py --help
```

## several vacancy titles

`-q` is passed to hh.ru search as is, so its query language works: `OR` to combine titles, `NAME:(...)` to search in vacancy titles only, quotes for exact phrases.

```
uv run main.py -q 'NAME:(devops OR "аналитик данных")'
```

on windows cmd use double quotes outside and `\"` inside:
```
uv run main.py -q "NAME:(devops OR \"аналитик данных\")"
```

results are one list sorted by relevance, the script takes the first `--pages` x `--per_page` of it and counts key skills over all of them together. titles are not split evenly, so to cover every found vacancy raise `--pages`.

don't separate titles with commas: hh.ru treats them as words that must all be present.

## note

api.hh.ru answers 403 to requests without an app token, so the script reads public hh.ru pages instead.
keep `--sleep` reasonable, too frequent requests may get you a captcha.
