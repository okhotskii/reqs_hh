import collections

from rich import box
from rich.console import Console
from rich.markup import escape
from rich.progress import BarColumn, MofNCompleteColumn, Progress, TextColumn, TimeRemainingColumn
from rich.table import Table

from args import args
from service import get_vacancy_ids, get_key_skills


if __name__ == "__main__":
    console = Console()
    width = max(len(query) for query in args.query)
    ids = []
    for query in args.query:
        found = get_vacancy_ids(f"NAME:({query})", args.area, args.limit, args.sleep)
        new = [vid for vid in found if vid not in ids]
        ids.extend(new)
        note = f"{len(found)} vacancies" + (f", {len(new)} new" if len(new) < len(found) else "")
        console.print(f"{escape(query):<{width}}  [dim]{note}")
    with Progress(
        TextColumn("[dim]collecting key skills"),
        BarColumn(),
        MofNCompleteColumn(),
        TimeRemainingColumn(),
        console=console,
    ) as progress:
        key_skills, skipped = get_key_skills(progress.track(ids), args.sleep)
    if skipped:
        console.print(f"[dim]skipped {skipped} unavailable vacancies")
    table = Table(box=box.SIMPLE_HEAD, header_style="bold")
    table.add_column("#", style="dim", justify="right")
    table.add_column("key skill")
    table.add_column("vacancies", justify="right")
    for i, (skill, count) in enumerate(collections.Counter(key_skills).most_common(30), 1):
        table.add_row(str(i), escape(skill), str(count))
    console.print(table)
