import pytest
from optimizer.parser import SQLParser
from optimizer.analyzer import QueryAnalyzer
from optimizer.advisor import IndexAdvisor


@pytest.fixture
def parser():
    return SQLParser()


@pytest.fixture
def analyzer():
    return QueryAnalyzer()


@pytest.fixture
def advisor():
    return IndexAdvisor()


def test_parse_tables(parser):
    ast = parser.parse("SELECT * FROM orders o JOIN users u ON o.user_id = u.id")
    assert "ORDERS" in ast.tables
    assert "USERS" in ast.tables


def test_detect_star(parser):
    ast = parser.parse("SELECT * FROM users")
    assert ast.has_star is True


def test_detect_subquery(parser):
    ast = parser.parse("SELECT * FROM orders WHERE user_id IN (SELECT id FROM users)")
    assert len(ast.subqueries) > 0


def test_analyzer_select_star(analyzer):
    issues = analyzer.analyze("SELECT * FROM orders")
    assert any(i.category == "select_star" for i in issues)


def test_advisor_where_column(advisor):
    suggestions = advisor.advise("SELECT * FROM orders WHERE orders.user_id = 1")
    assert any("user_id" in s.columns for s in suggestions)


def test_advisor_join_column(advisor):
    suggestions = advisor.advise("SELECT * FROM orders ON orders.user_id = users.id")
    sql = advisor.generate_sql(suggestions)
    assert len(sql) > 0
