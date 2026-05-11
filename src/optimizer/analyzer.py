"""Query performance analyzer."""

from dataclasses import dataclass


@dataclass
class PerformanceIssue:
    """A detected performance issue in a query."""
    severity: str  # low, medium, high, critical
    category: str  # missing_index, full_scan, cartesian, n_plus_1
    description: str
    suggestion: str


class QueryAnalyzer:
    """Analyze SQL queries for common performance issues."""

    ISSUE_PATTERNS = [
        {
            "pattern": "SELECT *",
            "severity": "medium",
            "category": "select_star",
            "desc": "SELECT * fetches all columns unnecessarily",
            "fix": "Select only required columns",
        },
        {
            "pattern": "NOT IN",
            "severity": "high",
            "category": "not_in_subquery",
            "desc": "NOT IN with subquery can be slow and handle NULLs incorrectly",
            "fix": "Use LEFT JOIN ... IS NULL or NOT EXISTS instead",
        },
        {
            "pattern": "OR",
            "severity": "low",
            "category": "or_condition",
            "desc": "OR conditions may prevent index usage",
            "fix": "Consider UNION ALL or separate queries",
        },
    ]

    def analyze(self, query: str) -> list[PerformanceIssue]:
        """Analyze a query and return detected issues."""
        issues = []
        query_upper = query.upper()

        for pattern in self.ISSUE_PATTERNS:
            if pattern["pattern"] in query_upper:
                issues.append(PerformanceIssue(
                    severity=pattern["severity"],
                    category=pattern["category"],
                    description=pattern["desc"],
                    suggestion=pattern["fix"],
                ))

        # Check for missing WHERE
        if "WHERE" not in query_upper and "SELECT" in query_upper:
            issues.append(PerformanceIssue(
                severity="high",
                category="full_scan",
                description="Query without WHERE clause will scan entire table",
                suggestion="Add appropriate WHERE conditions to limit results",
            ))

        return issues
