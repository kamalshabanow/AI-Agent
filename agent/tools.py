"""The agent's "hands": ordinary Python functions the LLM is allowed to call.

Each tool has two parts:
  1. a Python function that does the real work (read a file, write Excel ...)
  2. a JSON schema (in TOOLS) that tells the LLM the tool's name and arguments
"""
import json
import shutil

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill

from . import config

SHEET_COLUMNS = ["Tarix", "Göndərən", "Kateqoriya", "Prioritet", "Qısa xülasə", "Lazım olan addım"]
CATEGORIES = ["Sifariş", "Görüş", "Maliyyə", "Şikayət", "Təcili tapşırıq", "Spam/Reklam", "Digər"]
PRIORITIES = ["Yüksək", "Orta", "Aşağı"]
PRIORITY_COLORS = {"Yüksək": "F8D7DA", "Orta": "FFF3CD", "Aşağı": "D1E7DD"}

# Counters for the final report
stats = {"read": 0, "rows": 0, "drafts": 0, "events": 0}


def reset_output():
    """Start every run with an empty output/ folder, so results do not pile up."""
    if config.OUTPUT_DIR.exists():
        shutil.rmtree(config.OUTPUT_DIR)
    config.DRAFTS_DIR.mkdir(parents=True)
    for key in stats:
        stats[key] = 0


def _load_email(email_id: int) -> dict:
    path = config.INBOX_DIR / f"email_{int(email_id):02d}.json"
    if not path.exists():
        raise ValueError(f"Email {email_id} not found")
    return json.loads(path.read_text(encoding="utf-8"))


# ---------------------------------------------------------------- tools

def list_emails() -> list:
    """Short list of the inbox: id, sender, subject, date."""
    emails = []
    for path in sorted(config.INBOX_DIR.glob("email_*.json")):
        e = json.loads(path.read_text(encoding="utf-8"))
        emails.append({"id": e["id"], "from": e["from"], "subject": e["subject"], "date": e["date"]})
    return emails


def read_email(id: int) -> dict:
    """Full text of one email."""
    stats["read"] += 1
    return _load_email(id)


def save_to_sheet(row: dict) -> str:
    """Add one row to output/emails_summary.xlsx (creates the file with a header first)."""
    path = config.SHEET_PATH
    if path.exists():
        wb = load_workbook(path)
        ws = wb.active
    else:
        wb = Workbook()
        ws = wb.active
        ws.title = "Emails"
        ws.append(SHEET_COLUMNS)
        for cell in ws[1]:
            cell.font = Font(bold=True, color="FFFFFF")
            cell.fill = PatternFill("solid", fgColor="1F3A5F")
            cell.alignment = Alignment(vertical="center")
        for col, width in zip("ABCDEF", [17, 30, 16, 11, 55, 45]):
            ws.column_dimensions[col].width = width
        ws.freeze_panes = "A2"

    ws.append([row["date"], row["sender"], row["category"], row["priority"],
               row["summary"], row["action"]])
    new_row = ws.max_row
    for cell in ws[new_row]:
        cell.alignment = Alignment(wrap_text=True, vertical="top")
    color = PRIORITY_COLORS.get(row["priority"])
    if color:
        ws.cell(new_row, 4).fill = PatternFill("solid", fgColor=color)
    ws.auto_filter.ref = f"A1:F{new_row}"
    wb.save(path)
    stats["rows"] += 1
    return f"Row {new_row - 1} saved to {path.name}"


def draft_reply(id: int, text: str) -> str:
    """Save a reply draft to output/drafts/. Nothing is sent: a human reviews it first."""
    email = _load_email(id)
    path = config.DRAFTS_DIR / f"reply_{int(id):02d}.txt"
    path.write_text(
        f"Kimə: {email['from']}\nMövzu: Re: {email['subject']}\nStatus: QARALAMA (göndərilməyib)\n\n{text}\n",
        encoding="utf-8",
    )
    stats["drafts"] += 1
    return f"Draft saved: drafts/{path.name}"


def create_calendar_event(title: str, date: str, time: str) -> str:
    """Add a meeting to output/calendar.json."""
    path = config.CALENDAR_PATH
    events = json.loads(path.read_text(encoding="utf-8")) if path.exists() else []
    events.append({"title": title, "date": date, "time": time})
    path.write_text(json.dumps(events, ensure_ascii=False, indent=2), encoding="utf-8")
    stats["events"] += 1
    return f"Event added: {title} — {date} {time}"


# Name -> function, so the loop can call a tool by the name the LLM chose
TOOL_FUNCTIONS = {
    "list_emails": list_emails,
    "read_email": read_email,
    "save_to_sheet": save_to_sheet,
    "draft_reply": draft_reply,
    "create_calendar_event": create_calendar_event,
}


def run_tool(name: str, args: dict) -> str:
    """Run a tool and always return text (errors too, so the agent can react to them)."""
    try:
        result = TOOL_FUNCTIONS[name](**args)
    except Exception as exc:  # the agent sees the error and can try again
        return f"ERROR: {exc}"
    return result if isinstance(result, str) else json.dumps(result, ensure_ascii=False)


# ---------------------------------------------------------------- schemas for the LLM
# OpenAI Responses API format. strict=True: the model must follow the schema exactly
# (so every property is listed in "required" and no extra properties are allowed).

def _tool(name, description, properties, required):
    return {
        "type": "function",
        "name": name,
        "description": description,
        "parameters": {
            "type": "object",
            "properties": properties,
            "required": required,
            "additionalProperties": False,
        },
        "strict": True,
    }


ROW_SCHEMA = {
    "type": "object",
    "properties": {
        "date": {"type": "string", "description": "Email date, e.g. 2026-12-14 09:05"},
        "sender": {"type": "string", "description": "Sender name"},
        "category": {"type": "string", "enum": CATEGORIES},
        "priority": {"type": "string", "enum": PRIORITIES},
        "summary": {"type": "string", "description": "One-sentence summary"},
        "action": {"type": "string", "description": "What a person must do next"},
    },
    "required": ["date", "sender", "category", "priority", "summary", "action"],
    "additionalProperties": False,
}

TOOLS = [
    _tool("list_emails", "List all emails in the inbox (id, sender, subject, date).", {}, []),
    _tool("read_email", "Read the full text of one email by its id.",
          {"id": {"type": "integer"}}, ["id"]),
    _tool("save_to_sheet", "Add one summary row for an email to the Excel sheet. Write texts in Azerbaijani.",
          {"row": ROW_SCHEMA}, ["row"]),
    _tool("draft_reply", "Save a polite reply draft in Azerbaijani for an email. It is NOT sent.",
          {"id": {"type": "integer"}, "text": {"type": "string"}}, ["id", "text"]),
    _tool("create_calendar_event", "Put a meeting into the calendar. date = YYYY-MM-DD, time = HH:MM.",
          {"title": {"type": "string"}, "date": {"type": "string"}, "time": {"type": "string"}},
          ["title", "date", "time"]),
]
