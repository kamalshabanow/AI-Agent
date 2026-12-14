# Email Assistant Agent — AI agent demo

A small AI agent that automates a daily office task:
**read emails → understand → summarize → write to Excel → draft replies → add meetings to a calendar.**

Made for the presentation *"Süni intellekt agentləri və onların gündəlik işlərin avtomatlaşdırılmasında rolu"*.

## Folder structure

```
ai-agents-presentation/
├── .env                    # YOUR API key goes here (secret, not shared)
├── .env.example            # template of .env without a key
├── .gitignore              # keeps .env, .venv and output/ out of git
├── main.py                 # entry point: python main.py [--mock] [--fast]
├── agent/
│   ├── config.py           # settings (model name, paths, limits)
│   ├── loop.py             # the agent loop (ReAct): think → tool → result → repeat
│   ├── tools.py            # the 5 tools + their JSON schemas for the LLM
│   ├── openai_brain.py     # real brain: OpenAI GPT via the OpenAI SDK (function calling)
│   ├── mock_brain.py       # mock brain: pre-written decisions (no API key needed)
│   └── display.py          # colored terminal output (rich)
├── data/inbox/             # 8 sample emails in Azerbaijani (JSON)
├── output/                 # created by the agent: emails_summary.xlsx, drafts/, calendar.json
└── presentation/
    ├── Shabanov_Kamal_AI_Agentler_Teqdimat_.pdf   # final slides (14 pages, 16:9)
    ├── slides/index.html          # slide source (HTML/CSS)
    ├── build_pdf.ps1              # HTML → PDF with headless Chrome/Edge
    ├── images/                    # screenshots used on the slides
    └── speaker_notes.md           # what to say + live demo guide (Azerbaijani)
```

## Setup (Windows, PowerShell)

```powershell
cd ai-agents-presentation
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

If PowerShell blocks `Activate.ps1`, run once:
`Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`
(or use `.\.venv\Scripts\python main.py ...` without activating).

macOS / Linux: `python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt`

## Run

**Mock mode** — always works, no internet, no API key (use this in the live presentation):

```powershell
python main.py --mock
```

`--fast` removes the short pauses between steps.

**Live mode** — a real OpenAI model decides every step:

1. Create a key at platform.openai.com → **API keys** (the API is paid per token: you need billing/credit on your OpenAI account).
2. Open the `.env` file in the project root (e.g. `notepad .env`) and paste the key after `=`:
   ```
   OPENAI_API_KEY=sk-...
   AGENT_MODEL=gpt-6-luna
   AGENT_REASONING_EFFORT=low
   ```
   No quotes, no spaces. Save the file. (If `.env` is missing: `copy .env.example .env`.)
3. Run:
   ```powershell
   python main.py
   ```

`config.py` reads `.env` at start-up. A variable set in the terminal (`$env:OPENAI_API_KEY = ...`) wins over the file.
`AGENT_MODEL` picks the model (default `gpt-6-luna`, OpenAI's most cost-efficient model; `gpt-6.2-sol` is stronger, `gpt-6.3-astra` is the flagship).
`AGENT_REASONING_EFFORT` sets how much the model thinks (`none`, `low`, `medium`, `high`; default `low`). `none` uses the fewest tokens but prints no `[Thought]` summaries.
If the key is empty, `main.py` switches to mock mode automatically.
Never put the key in the code, in slides or in screenshots, and never share `.env` (it is in `.gitignore`).

Results appear in `output/` (it is cleared at the start of every run):
- `emails_summary.xlsx` — date, sender, category, priority, short summary, action needed
- `drafts/reply_XX.txt` — reply drafts (**never sent** — a human reviews them)
- `calendar.json` — meetings and deadlines

## How it works (short)

1. `loop.py` sends the goal + history + tool list to the "brain".
2. The brain answers with a short thought and one or more **tool calls** (`read_email(3)` …).
3. The loop runs the tools (`tools.py`), prints `[Thought] → [Tool] → [Result]`, and sends the results back.
4. Repeat until the brain stops calling tools → `[Done]` + report (emails, drafts, events, time saved).

Mock mode swaps only the brain: the loop and tools are the same and really write the files.

Notes on the live mode (`openai_brain.py`):
- Uses the OpenAI **Responses API** (`client.responses.create`) with function calling; all tools use `strict: true`, so arguments always match the schema.
- `reasoning={"effort": AGENT_REASONING_EFFORT, "summary": "auto"}`: the short reasoning summaries are printed as `[Thought]`. Raise the effort for harder tasks (slower, more tokens) or set `none` to save tokens.
- If you choose a model that does not support reasoning settings, remove the `reasoning=` line.
- The live mode was tested against a fake local server (request format and the loop), not with a real key; the mock mode was tested end to end.

## Rebuild the PDF

Edit `presentation/slides/index.html`, then:

```powershell
powershell -ExecutionPolicy Bypass -File presentation\build_pdf.ps1
```
