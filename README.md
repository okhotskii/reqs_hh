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

the same position can be named differently, so `-q` takes several titles separated by commas. each title is searched separately (`-n` vacancies per title, 100 by default), vacancies found by several titles are counted once, key skills of all of them go to one top.

```
uv run main.py -q "devops, sre, инженер по надежности"
```

titles are searched in vacancy titles only. to search in vacancy descriptions too, add `--anywhere`:

```
uv run main.py -q "devops" --anywhere
```

## note

api.hh.ru answers 403 to requests without an app token, so the script reads public hh.ru pages instead.
keep `--sleep` reasonable, too frequent requests may get you a captcha.
