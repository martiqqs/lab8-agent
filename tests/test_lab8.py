from typing import Any

import pytest

from lab8.database import QueryError, SQLiteGateway, validate_select
from lab8.knowledge_base import KnowledgeBase, tokenize
from lab8.tools import run_department_query


@pytest.fixture(scope="module")
def kb() -> KnowledgeBase:
    return KnowledgeBase.from_directory()


@pytest.fixture(scope="module")
def gateway() -> SQLiteGateway:
    return SQLiteGateway()


def test_tokenize_stems_ukrainian_forms() -> None:
    assert tokenize("Криптографія") == tokenize("криптографії")


def test_retrieve_finds_discipline(kb: KnowledgeBase) -> None:
    results = kb.search("Яка форма контролю з криптографії?")
    assert results[0].chunk.title == "Криптографія"


def test_retrieve_finds_rules(kb: KnowledgeBase) -> None:
    results = kb.search("скільки разів можна перескладати іспит")
    assert results[0].chunk.title == "Перескладання"


def test_retrieve_returns_nothing_for_unrelated(kb: KnowledgeBase) -> None:
    assert kb.search("рецепт борщу") == []


def test_database_has_lab4_data(gateway: SQLiteGateway) -> None:
    _, rows = gateway.select("SELECT COUNT(*) FROM teaching_assignments")
    assert rows == [(25,)]


def test_tool_joins_tables(gateway: SQLiteGateway) -> None:
    sql = """
        SELECT d.discipline_name, ta.classroom_number
        FROM teachers t
        JOIN teaching_assignments ta ON ta.teacher_id = t.teacher_id
        JOIN disciplines d ON d.discipline_id = ta.discipline_id
        WHERE t.full_name LIKE 'Гасілін%'
    """
    result = run_department_query(gateway, sql)
    assert "Технології вебпрограмування | 101а" in result


@pytest.mark.parametrize(
    "sql",
    [
        "DELETE FROM teachers",
        "DROP TABLE teachers",
        "SELECT 1; DELETE FROM teachers",
        "UPDATE teachers SET phone = '0'",
    ],
)
def test_only_select_is_allowed(sql: str) -> None:
    with pytest.raises(QueryError):
        validate_select(sql)


def test_tool_returns_error_text(gateway: SQLiteGateway) -> None:
    assert run_department_query(gateway, "DELETE FROM teachers").startswith("Помилка")
    _, rows = gateway.select("SELECT COUNT(*) FROM teachers")
    assert rows == [(15,)]


def test_graph_calls_tool_and_answers(
    kb: KnowledgeBase, gateway: SQLiteGateway
) -> None:
    pytest.importorskip("langgraph")
    from langchain_core.language_models.fake_chat_models import (
        GenericFakeChatModel,
    )
    from langchain_core.messages import AIMessage, ToolMessage

    from lab8.graph import build_graph, initial_state

    class FakeToolModel(GenericFakeChatModel):
        def bind_tools(self, tools: Any, **kwargs: Any) -> Any:
            return self

    sql = "SELECT COUNT(*) FROM teachers"
    llm = FakeToolModel(
        messages=iter(
            [
                AIMessage(
                    content="",
                    tool_calls=[
                        {"name": "query_department_db", "args": {"sql": sql}, "id": "1"}
                    ],
                ),
                AIMessage(content="На кафедрах працює 15 викладачів."),
            ]
        )
    )
    app = build_graph(llm, kb, gateway)
    result = app.invoke(initial_state("Скільки викладачів?"))

    tool_messages = [m for m in result["messages"] if isinstance(m, ToolMessage)]
    assert tool_messages[0].content == "COUNT(*)\n15"
    assert result["answer"] == "На кафедрах працює 15 викладачів."
