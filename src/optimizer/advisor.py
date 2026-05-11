"""Index advisor — suggest indexes based on query patterns."""

import re
from dataclasses import dataclass, field


@dataclass
class IndexSuggestion:
    """A suggested database index."""
    table: str
    columns: list[str]
    index_type: str = "btree"
    reason: str = ""
    priority: str = "medium"


class IndexAdvisor:
    """Analyze query patterns and suggest optimal indexes."""

    def advise(self, query: str) -> list[IndexSuggestion]:
        """Analyze a query and suggest indexes."""
        suggestions = []
        query_upper = query.upper()

        # Extract WHERE columns
        where_match = re.search(r'WHERE\s+(.+?)(?=(?:GROUP|ORDER|LIMIT|$))', query_upper, re.DOTALL)
        if where_match:
            conditions = where_match.group(1)
            columns = re.findall(r'(\w+)\.(\w+)\s*(?:=|>|<|>=|<=|IN|LIKE|BETWEEN)', conditions)
            for table, col in columns:
                suggestions.append(IndexSuggestion(
                    table=table.lower(),
                    columns=[col.lower()],
                    reason=f"Used in WHERE clause filtering",
                    priority="high",
                ))

        # Extract JOIN columns
        join_match = re.findall(r'ON\s+(\w+)\.(\w+)\s*=\s*(\w+)\.(\w+)', query_upper)
        for t1, c1, t2, c2 in join_match:
            suggestions.append(IndexSuggestion(
                table=t2.lower(),
                columns=[c2.lower()],
                reason=f"Used in JOIN condition with {t1.lower()}.{c1.lower()}",
                priority="high",
            ))

        # Extract ORDER BY columns
        order_match = re.findall(r'ORDER\s+BY\s+(\w+)', query_upper)
        for col in order_match:
            suggestions.append(IndexSuggestion(
                table="unknown",
                columns=[col.lower()],
                reason="Used in ORDER BY for sort optimization",
                priority="medium",
            ))

        return suggestions

    def generate_sql(self, suggestions: list[IndexSuggestion], dialect: str = "postgresql") -> list[str]:
        """Generate CREATE INDEX statements."""
        stmts = []
        for s in suggestions:
            idx_name = f"idx_{s.table}_{'_'.join(s.columns)}"
            cols = ", ".join(s.columns)
            stmts.append(f"CREATE INDEX {idx_name} ON {s.table} ({cols});")
        return stmts
