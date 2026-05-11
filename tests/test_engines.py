import pytest
import asyncio
from engines.mimo import MiMoEngine
from engines.claude import ClaudeEngine
from engines.gpt import GPTEngine
from engines.gemini import GeminiEngine
from engines.router import EngineRouter


@pytest.fixture
def router():
    return EngineRouter()


@pytest.mark.asyncio
async def test_mimo_optimize(router):
    result = await router.optimize_single("mimo", "SELECT * FROM orders WHERE user_id = 1")
    assert result.engine_name == "MiMo"
    assert result.tokens_used > 0
    assert result.speedup_estimate > 1.0


@pytest.mark.asyncio
async def test_all_backends(router):
    results = await router.optimize_compare("SELECT * FROM users WHERE active = true")
    assert len(results) == 4
    assert "mimo" in results
    assert "claude" in results
    assert "gpt" in results
    assert "gemini" in results


@pytest.mark.asyncio
async def test_best_result(router):
    result = await router.optimize_best("SELECT * FROM products WHERE price > 100")
    assert result.speedup_estimate >= 1.0
