"""Email Assistant Agent — entry point.

    python main.py            # real OpenAI model if OPENAI_API_KEY is set, else mock
    python main.py --mock     # always mock (pre-written decisions, no internet)
"""
import argparse
import sys
import time

from agent import config, display
from agent.loop import run_agent
from agent.tools import list_emails, reset_output, stats


def main():
    parser = argparse.ArgumentParser(description="Email Assistant Agent demo")
    parser.add_argument("--mock", action="store_true", help="use pre-written decisions (no API call)")
    parser.add_argument("--fast", action="store_true", help="mock mode without pauses")
    parser.add_argument("--save-svg", metavar="FILE", help="also save the terminal output as an SVG image")
    args = parser.parse_args()

    use_mock = args.mock or not config.API_KEY
    if use_mock:
        from agent.mock_brain import MockBrain
        brain = MockBrain(delay=0 if args.fast else 0.35)
        mode = "MOCK" + ("" if args.mock else " (OPENAI_API_KEY tapılmadı — .env faylına yazın)")
    else:
        from agent.openai_brain import OpenAIBrain
        brain = OpenAIBrain(config.MODEL)
        mode = "LIVE"

    display.header(mode, "pre-written decisions" if use_mock else config.MODEL)
    reset_output()

    start = time.time()
    run_agent(brain)
    seconds = time.time() - start

    display.report(stats, len(list_emails()), seconds, config.MANUAL_MINUTES_PER_EMAIL)
    display.console.print(f"[dim]Nəticələr: {config.OUTPUT_DIR}[/dim]")

    if args.save_svg:
        display.console.save_svg(args.save_svg, title="Email Assistant Agent")


if __name__ == "__main__":
    # Make Azerbaijani letters (ə, ş, ğ ...) print correctly in the Windows console
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()
