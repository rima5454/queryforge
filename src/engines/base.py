"""Base engine interface for LLM backends."""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Optional
import time


@dataclass
class OptimizationResult:
    """Result from a query optimization."""
    engine_name: str
    original_query: str
    optimized_query: str
    explanation: str
    index_suggestions: list[str] = field(default_factory=list)
    speedup_estimate: float = 1.0
    tokens_used: int = 0
    latency_ms: float = 0.0
    confidence: float = 0.0


class BaseEngine(ABC):
    """Base class for all LLM optimization engines."""

    def __init__(self, name: str, api_key: str = "", model: str = ""):
        self.name = name
        self.api_key = api_key
        self.model = model
        self.total_tokens = 0
        self.total_queries = 0

    @abstractmethod
    async def optimize(self, query: str, schema: str = "", dialect: str = "postgresql") -> OptimizationResult:
        """Optimize a SQL query."""
        ...

    @abstractmethod
    def get_cost_per_1k_tokens(self) -> float:
        """Return cost per 1K tokens in USD."""
        ...

    def get_stats(self) -> dict:
        return {
            "engine": self.name,
            "model": self.model,
            "total_queries": self.total_queries,
            "total_tokens": self.total_tokens,
            "avg_tokens": self.total_tokens // max(self.total_queries, 1),
        }
