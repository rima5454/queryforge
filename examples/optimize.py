"""Example: Optimize a query using all backends."""

import asyncio
from engines.router import EngineRouter


async def main():
    router = EngineRouter()

    query = """
    SELECT * FROM orders o
    JOIN users u ON o.user_id = u.id
    WHERE u.country = 'US'
    AND o.created_at > '2026-01-01'
    ORDER BY o.total DESC
    """

    print("=== Single Backend (MiMo) ===")
    result = await router.optimize_single("mimo", query)
    print(f"Speedup: {result.speedup_estimate}x")
    print(f"Tokens: {result.tokens_used}")
    print(f"Suggestions: {result.index_suggestions}")

    print("\n=== All Backends Comparison ===")
    results = await router.optimize_compare(query)
    for name, r in results.items():
        print(f"  {name}: {r.speedup_estimate}x speedup, {r.tokens_used} tokens, {r.confidence:.0%} confidence")

    print("\n=== Best Result ===")
    best = await router.optimize_best(query)
    print(f"Winner: {best.engine_name} with {best.speedup_estimate}x speedup")


if __name__ == "__main__":
    asyncio.run(main())
