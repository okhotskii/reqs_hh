top key skills in hh.ru vacancies for one or several titles of the same position

![demo](demo.gif)

## clone & run

> [!IMPORTANT]
> you have to have uv installed to run the script with these commands

```
git clone https://github.com/okhotskii/reqs_hh.git
cd reqs_hh
uv run main.py -q "инженер технической поддержки, инженер сопровождения"
```

`uv run` creates the virtual environment and installs dependencies on the first run.

## note

keep `--sleep` reasonable, too frequent requests may get you a captcha.
