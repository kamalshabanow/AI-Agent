"""Pretty terminal output with `rich`: one colored line per agent step."""
import json

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

# record=True lets us save the whole output as an SVG image for the slides
console = Console(record=True, highlight=False)


def _short(text: str, limit: int = 110) -> str:
    text = " ".join(str(text).split())
    return text if len(text) <= limit else text[: limit - 1] + "…"


def header(mode: str, model: str):
    console.print(Panel.fit(
        f"[bold]📧 Email Assistant Agent[/bold]\n"
        f"Rejim (mode): [bold magenta]{mode}[/bold magenta]   Model: [cyan]{model}[/cyan]",
        border_style="blue",
    ))


def step(n: int):
    console.rule(f"[dim]Step {n}[/dim]", style="grey30")


def thought(text: str):
    console.print(f"[bold cyan][Thought][/bold cyan] [italic]{_short(text, 220)}[/italic]")


def tool_call(name: str, args: dict):
    # Show short arguments, e.g. read_email(3) or save_to_sheet(category='Görüş', ...)
    if name == "save_to_sheet":
        r = args.get("row", {})
        shown = f"category='{r.get('category')}', priority='{r.get('priority')}'"
    elif name == "draft_reply":
        shown = f"{args.get('id')}, text='{_short(args.get('text', ''), 40)}'"
    elif name == "read_email":
        shown = str(args.get("id"))
    else:
        shown = ", ".join(f"{k}='{v}'" for k, v in args.items())
    console.print(f"  [bold yellow]→ [Tool][/bold yellow] {name}({shown})")


def tool_result(name: str, text: str):
    # Raw JSON is long: show a friendly one-line version for the audience
    try:
        data = json.loads(text)
    except ValueError:
        data = None
    if name == "list_emails" and isinstance(data, list):
        text = f"{len(data)} məktub: " + "; ".join(f"#{e['id']} {e['subject']}" for e in data[:3]) + " …"
    elif name == "read_email" and isinstance(data, dict):
        sender = data["from"].split("<")[0].strip()
        text = f"Kimdən: {sender} | Mövzu: {data['subject']}"
    console.print(f"  [green]→ [Result][/green] [dim]{_short(text)}[/dim]")


def done(text: str):
    console.print(Panel(text.strip(), title="[bold green][Done][/bold green]", border_style="green"))


def warning(text: str):
    console.print(f"[bold red][!][/bold red] {text}")


def report(stats: dict, emails: int, seconds: float, manual_min: int):
    manual = emails * manual_min
    table = Table(title="📊 Hesabat (Report)", title_style="bold", show_header=True,
                  header_style="bold white on dark_blue", border_style="blue")
    table.add_column("Göstərici")
    table.add_column("Nəticə", justify="right")
    table.add_row("Emal olunan məktublar", str(emails))
    table.add_row("Excel-ə yazılan sətirlər", str(stats["rows"]))
    table.add_row("Cavab qaralamaları (drafts)", str(stats["drafts"]))
    table.add_row("Təqvim hadisələri (events)", str(stats["events"]))
    table.add_row("Əl ilə (təxmini)", f"~{manual} dəq ({manual_min} dəq × {emails})")
    table.add_row("Agent ilə", f"{seconds:.1f} san")
    table.add_row("[bold]Qənaət olunan vaxt[/bold]", f"[bold green]~{manual - seconds / 60:.0f} dəq[/bold green]")
    console.print(table)
