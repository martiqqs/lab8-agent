import sys
from typing import Any

from langchain_core.language_models import BaseChatModel
from langchain_core.messages import AIMessage, ToolMessage
from langchain_openai import ChatOpenAI
from pydantic import SecretStr

from lab8.config import Settings, load_settings
from lab8.database import SQLiteGateway
from lab8.graph import build_graph, initial_state, message_text
from lab8.knowledge_base import KnowledgeBase


def create_llm(settings: Settings) -> BaseChatModel:
    return ChatOpenAI(
        model=settings.model,
        api_key=SecretStr(settings.api_key),
        base_url=settings.base_url,
        temperature=0,
        default_headers={"X-Title": "Lab8 Department Assistant"},
    )


def print_result(result: dict[str, Any]) -> None:
    print("\n[retrieve] Знайдені джерела:")
    for source in result["sources"] or ["(немає)"]:
        print(f"  - {source}")
    for message in result["messages"]:
        if isinstance(message, AIMessage):
            for call in message.tool_calls:
                print(f"\n[tool call] {call['name']}")
                print(f"  SQL: {call['args'].get('sql', call['args'])}")
            model = message.response_metadata.get("model_name")
            if model:
                print(f"\n[generate] модель: {model}")
        elif isinstance(message, ToolMessage):
            print("\n[tool result]")
            print("  " + message_text(message).replace("\n", "\n  "))
    print("\n[answer]")
    print(result["answer"])


def main() -> None:
    settings = load_settings()
    app = build_graph(
        create_llm(settings), KnowledgeBase.from_directory(), SQLiteGateway()
    )
    if len(sys.argv) > 1:
        print_result(app.invoke(initial_state(" ".join(sys.argv[1:]))))
        return
    print("Асистент кафедри БІТ. Порожній рядок або 'exit' — вихід.")
    while True:
        question = input("\nПитання: ").strip()
        if question in ("", "exit"):
            break
        print_result(app.invoke(initial_state(question)))


if __name__ == "__main__":
    main()
