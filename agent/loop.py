"""The agent loop (ReAct): THINK -> ACT (call a tool) -> OBSERVE (see result) -> repeat.

The loop does not care whether the "brain" is the real OpenAI model or the
mock brain: both return a response whose `output` is a list of items
(reasoning, message, function_call), like the OpenAI Responses API.
"""
import json

from . import config, display
from .tools import run_tool

SYSTEM_PROMPT = """You are an email assistant agent for a small office-supply company \
in Baku ("Xəzər Ofis Təchizatı"). Process the whole inbox, one email at a time:
1. list the inbox, then read each email;
2. save one summary row per email to the sheet;
3. draft a short, polite reply in Azerbaijani when a reply is needed (never for spam/ads);
4. add meetings and hard deadlines to the calendar.
Before each tool call, write one short sentence about what you are doing and why.
Never promise refunds or prices yourself: say a colleague will confirm.
All texts you write (sheet rows, drafts, final summary) must be in Azerbaijani.
At the end, give a 2-3 sentence summary of what you did and what needs a human."""

GOAL = "Gələnlər qutusundakı bütün məktubları emal et: oxu, xülasə et, cədvələ yaz, lazım olanlara cavab qaralaması hazırla və görüşləri təqvimə əlavə et."


def _message_text(item) -> str:
    """Text of a 'message' item (an answer may also be a refusal)."""
    parts = []
    for part in item.content:
        if part.type == "output_text":
            parts.append(part.text)
        elif part.type == "refusal":
            parts.append(f"(refusal) {part.refusal}")
    return " ".join(parts).strip()


def run_agent(brain) -> str:
    """Run the loop until the model stops calling tools. Returns the final answer."""
    history = [{"role": "user", "content": GOAL}]

    for step in range(1, config.MAX_STEPS + 1):
        display.step(step)

        # 1) THINK: the model looks at everything so far and decides the next action
        response = brain.ask(SYSTEM_PROMPT, history)
        if response.status != "completed":
            display.warning(f"The response stopped early (status: {response.status}).")
            return ""

        # Keep every output item in the history (the agent's short-term memory)
        history += response.output

        calls = [item for item in response.output if item.type == "function_call"]
        finished = not calls

        for item in response.output:
            if item.type == "reasoning":
                for part in item.summary:
                    display.thought(part.text)
            elif item.type == "message":
                text = _message_text(item)
                if text:
                    display.done(text) if finished else display.thought(text)
            elif item.type == "function_call":
                # 2) ACT: run the tool the model chose
                try:
                    args = json.loads(item.arguments)
                except json.JSONDecodeError:
                    args = None
                if args is None:
                    result = "ERROR: arguments are not valid JSON"
                else:
                    display.tool_call(item.name, args)
                    result = run_tool(item.name, args)
                # 3) OBSERVE: show the result and give it back to the model
                display.tool_result(item.name, result)
                history.append(
                    {"type": "function_call_output", "call_id": item.call_id, "output": result}
                )

        if finished:
            return response.output_text

    display.warning(f"Stopped after {config.MAX_STEPS} steps (safety limit).")
    return ""
