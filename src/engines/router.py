"""Multi-backend router — run queries through multiple engines and compare."""

from typing import Optional
from .base import BaseEngine, OptimizationResult
from .mimo import MiMoEngine
from .claude import ClaudeEngine
from .gpt import GPTEngine
from .gemini import GeminiEngine
import asyncio


class EngineRouter:
    """
    Routes queries to one or more LLM backends.

    Modes:
    - single: Use one specific backend
    - compare: Run all backends and return best result
    - consensus: Run all, pick result with highest agreement
    """

    ENGINES = {
        "mimo": MiMoEngine,
        "claude": ClaudeEngine,
        "gpt": GPTEngine,
        "gemini": GeminiEngine,
    }

    def __init__(self, api_keys: dict[str, str] = None):
        self.api_keys = api_keys or {}
        self.engines: dict[str, BaseEngine] = {}
        self._init_engines()

    def _init_engines(self):
        for name, cls in self.ENGINES.items():
            key = self.api_keys.get(name, "")
            self.engines[name] = cls(api_key=key)

    async def optimize_single(self, backend: str, query: str, **kwargs) -> OptimizationResult:
        """Optimize using a single backend."""
        engine = self.engines.get(backend)
        if not engine:
            raise ValueError(f"Unknown backend: {backend}. Available: {list(self.engines.keys())}")
        return await engine.optimize(query, **kwargs)

    async def optimize_compare(self, query: str, **kwargs) -> dict[str, OptimizationResult]:
        """Run all backends and return all results for comparison."""
        tasks = {
            name: engine.optimize(query, **kwargs)
            for name, engine in self.engines.items()
        }
        results = {}
        for name, task in tasks.items():
            results[name] = await task
        return results

    async def optimize_best(self, query: str, **kwargs) -> OptimizationResult:
        """Run all backends and return the best result."""
        results = await self.optimize_compare(query, **kwargs)
        return max(results.values(), key=lambda r: r.speedup_estimate)

    def get_all_stats(self) -> dict:
        return {name: engine.get_stats() for name, engine in self.engines.items()}

    def get_total_stats(self) -> dict:
        total_tokens = sum(e.total_tokens for e in self.engines.values())
        total_queries = sum(e.total_queries for e in self.engines.values())
        return {
            "backends": len(self.engines),
            "total_tokens": total_tokens,
            "total_queries": total_queries,
        }
