"""Run a single synthetic ADR review in a version-pinned managed session."""
import argparse
import os
from pathlib import Path
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parent


def output(name):
    return subprocess.check_output(
        ["terraform", "output", "-raw", name], cwd=ROOT, text=True
    ).strip()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("adr", nargs="?", type=Path, default=ROOT / "sample-adr.md")
    parser.add_argument("--version", type=int, help="Agent version; defaults to Terraform's recorded version")
    parser.add_argument("--budget-cents", type=int, default=50, help="Session list-cost target in USD cents (default 50)")
    args = parser.parse_args()
    if args.budget_cents < 1 or (args.version is not None and args.version < 1):
        parser.error("Version and budget must be positive integers")
    if not os.environ.get("ANTHROPIC_API_KEY"):
        parser.error("Set a developer API key for the same test workspace as Terraform")
    from anthropic import Anthropic

    text = args.adr.read_text(encoding="utf-8")
    version = args.version if args.version is not None else int(output("agent_version"))
    client = Anthropic(timeout=120.0)
    start = time.monotonic()
    session = client.beta.sessions.create(
        agent={"type": "agent", "id": output("agent_id"), "version": version},
        environment_id=output("environment_id"),
        title=f"Adjust Accordingly ADR review v{version}",
        budget={"type": "limit", "max_list_cost": {"amount": str(args.budget_cents), "currency": "USD"}},
    )
    print(f"Session: {session.id}\nAgent version: {version}\nInput: {args.adr.name}", flush=True)
    finished = False
    received_text = False
    with client.beta.sessions.events.stream(session.id) as stream:
        client.beta.sessions.events.send(session.id, events=[{
            "type": "user.message", "content": [{"type": "text", "text": text}]
        }])
        for event in stream:
            if event.type == "agent.message":
                for block in event.content:
                    if block.type == "text":
                        print(block.text, flush=True)
                        received_text = True
            elif event.type == "agent.tool_use":
                print(f"[Unexpected tool use: {event.name}]", flush=True)
            elif event.type == "session.status_idle":
                print(f"\nIdle event: {event}", flush=True)
                finished = True
                break
    print(f"Elapsed seconds: {time.monotonic() - start:.1f}")
    if not finished or not received_text:
        raise RuntimeError("No complete text review observed; inspect session before retrying")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"Review failed: {type(exc).__name__}: {exc}", file=sys.stderr)
        sys.exit(1)
