"""The real "brain": an OpenAI model via the OpenAI Python SDK (Responses API + function calling)."""
from openai import OpenAI

from . import config
from .tools import TOOLS


class OpenAIBrain:
    def __init__(self, model: str):
        self.client = OpenAI()   # reads OPENAI_API_KEY from the environment
        self.model = model

    def ask(self, system: str, history: list):
        """One LLM call: the model sees the instructions, the history and the
        tool list, and answers with text and/or function calls."""
        return self.client.responses.create(
            model=self.model,
            instructions=system,
            input=history,
            tools=TOOLS,
            # effort comes from .env (default "low": enough for sorting emails);
            # "summary" gives a short summary of the reasoning, printed as [Thought]
            reasoning={"effort": config.REASONING_EFFORT, "summary": "auto"},
        )
