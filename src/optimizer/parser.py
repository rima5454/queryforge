"""SQL query parser — extract tables, joins, conditions from queries."""

import re
from dataclasses import dataclass, field


@dataclass
class QueryAST:
    """Parsed SQL query structure."""
    tables: list[str] = field(default_factory=list)
    joins: list[dict] = field(default_factory=list)
    conditions: list[str] = field(default_factory=list)
    subqueries: list[str] = field(default_factory=list)
    aggregations: list[str] = field(default_factory=list)
    order_by: list[str] = field(default_factory=list)
    has_limit: bool = False
    has_star: bool = False
    dialect: str = "postgresql"


class SQLParser:
    """Parse SQL queries into structured AST for optimization context."""

    def parse(self, query: str, dialect: str = "postgresql") -> QueryAST:
        """Parse a SQL query and extract components."""
        ast = QueryAST(dialect=dialect)
        query_upper = query.upper()

        # Extract tables
        from_match = re.findall(r'FROM\s+(\w+)', query_upper)
        join_match = re.findall(r'JOIN\s+(\w+)', query_upper)
        ast.tables = list(set(from_match + join_match))

        # Detect joins
        join_types = re.findall(r'(INNER|LEFT|RIGHT|FULL|CROSS)\s+JOIN\s+(\w+)\s+ON\s+(.+?)(?=(?:LEFT|RIGHT|INNER|FULL|CROSS|WHERE|GROUP|ORDER|LIMIT|$))', query_upper, re.DOTALL)
        for jt, table, condition in join_types:
            ast.joins.append({"type": jt, "table": table, "on": condition.strip()})

        # Detect WHERE conditions
        where_match = re.search(r'WHERE\s+(.+?)(?=(?:GROUP|ORDER|LIMIT|$))', query_upper, re.DOTALL)
        if where_match:
            ast.conditions = [c.strip() for c in where_match.group(1).split('AND')]

        # Detect subqueries
        ast.subqueries = re.findall(r'\(SELECT\s+.+?\)', query_upper, re.DOTALL)

        # Detect SELECT *
        ast.has_star = bool(re.search(r'SELECT\s+\*', query_upper))

        # Detect LIMIT
        ast.has_limit = 'LIMIT' in query_upper

        # Detect aggregations
        agg_funcs = re.findall(r'(COUNT|SUM|AVG|MIN|MAX)\s*\(', query_upper)
        ast.aggregations = list(set(agg_funcs))

        return ast

    def get_optimization_hints(self, ast: QueryAST) -> list[str]:
        """Generate optimization hints based on AST analysis."""
        hints = []
        if ast.has_star:
            hints.append("Avoid SELECT * — specify only needed columns")
        if ast.subqueries:
            hints.append("Consider converting subqueries to JOINs")
        if len(ast.tables) > 3 and not ast.joins:
            hints.append("Multiple tables without explicit JOINs — check for cartesian products")
        if ast.aggregations and not ast.has_limit:
            hints.append("Aggregation without LIMIT — consider adding for safety")
        return hints
