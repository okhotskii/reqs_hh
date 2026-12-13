## clone & run

> [!IMPORTANT]
> you have to have uv installed to run the script with these commands

```
git clone https://github.com/okhotskii/reqs_hh.git
cd reqs_hh
uv run main.py -q "инженер технической поддержки, инженер сопровождения"
```

`uv run` creates the virtual environment and installs dependencies on the first run.

### with activated venv

Linux & MacOS:
```
uv sync
source .venv/bin/activate
python main.py -q "инженер технической поддержки, инженер сопровождения"
```

Windows (PowerShell):
```
uv sync
.venv\Scripts\Activate.ps1
python main.py -q "инженер технической поддержки, инженер сопровождения"
```

## note

keep `--sleep` reasonable, too frequent requests may get you a captcha.
