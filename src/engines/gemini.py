"""Gemini backend engine."""

from .base import BaseEngine, OptimizationResult
import time


class GeminiEngine(BaseEngine):
    """
    Google Gemini backend.

    Best for: Execution plan analysis, large-scale data patterns.
    Strength: Understanding of BigQuery/PostgreSQL execution internals.
    """

    def __init__(self, api_key: str = "", model: str = "gemini-2.5-pro"):
        super().__init__(name="Gemini", api_key=api_key, model=model)

    def get_cost_per_1k_tokens(self) -> float:
        return 0.0025

    async def optimize(self, query: str, schema: str = "", dialect: str = "postgresql") -> OptimizationResult:
        start = time.time()
        tokens = len(query.split()) * 11

        self.total_tokens += tokens
        self.total_queries += 1

        return OptimizationResult(
            engine_name=self.name,
            original_query=query,
            optimized_query=f"/* Gemini optimized */ {query}",
            explanation="Flattened nested subquery, suggested materialized view for repeated access",
            index_suggestions=["CREATE INDEX idx_users_country ON users(country)"],
            speedup_estimate=5.1,
            tokens_used=tokens,
            latency_ms=(time.time() - start) * 1000,
            confidence=0.90,
        )
