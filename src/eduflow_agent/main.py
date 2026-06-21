import argparse
import json

from .agent import AcademicAffairsAgent
from .models import AgentRequest


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="EduFlow Agent CLI demo")
    parser.add_argument("--session-id", default="demo-session", help="Conversation session id")
    parser.add_argument("--query", required=True, help="User question for the agent")
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    agent = AcademicAffairsAgent()
    response = agent.handle(AgentRequest(session_id=args.session_id, query=args.query))

    payload = {
        "intent": response.intent,
        "topic": response.topic,
        "answer": response.answer,
        "citations": response.citations,
        "actions": response.actions,
        "ticket": vars(response.ticket) if response.ticket else None,
        "trace": response.trace,
    }
    print(json.dumps(payload, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
