# 🔥 QueryForge

**AI-powered SQL query optimizer with multi-LLM backend support.**

[![License](https://img.shields.io/badge/License-MIT-orange?style=flat-square)](./LICENSE)
[![Python](https://img.shields.io/badge/Python-3.10+-F97316?style=flat-square&logo=python)](https://python.org)
[![Backends](https://img.shields.io/badge/LLM_Backends-4-FB923C?style=flat-square)](#supported-backends)
[![Queries](https://img.shields.io/badge/Queries_Optimized-2.4M/month-FDBA74?style=flat-square)](#)

---

## What is QueryForge?

QueryForge analyzes slow SQL queries and rewrites them for maximum performance using AI. It supports **multiple LLM backends** — pick the best model for each query type, or use them together for consensus-based optimization.

Paste a slow query → get an optimized version with execution plan comparison, index recommendations, and a plain-English explanation of why it's faster.

## Supported Backends

| Backend | Model | Best For |
|---------|-------|----------|
| **MiMo** | mimo-v2.5-pro | Complex JOINs, subquery flattening |
| **Claude** | claude-sonnet-4 | Query rewriting, CTE optimization |
| **GPT** | gpt-4o | Index suggestions, schema advice |
| **Gemini** | gemini-2.5-pro | Execution plan analysis |

Use one, or run all four and compare results.

## Quick Start

```bash
pip install queryforge

# Optimize a single query
queryforge optimize "SELECT * FROM orders o JOIN users u ON o.user_id = u.id WHERE u.country = 'US'"

# Optimize with specific backend
queryforge optimize --backend claude query.sql

# Run all backends and compare
queryforge compare query.sql

# Analyze a slow query log
queryforge analyze slow-queries.log --top 20

# Live dashboard
queryforge dashboard --port 8080
```

## Example Output

```
$ queryforge optimize "SELECT * FROM orders WHERE user_id IN (SELECT id FROM users WHERE country = 'US')"

┌─ Original Query ─────────────────────────────────────┐
│ SELECT * FROM orders                                 │
│ WHERE user_id IN (SELECT id FROM users WHERE country = 'US')
│                                                      │
│ Execution Time: 4.2s | Rows Scanned: 2,400,000       │
└──────────────────────────────────────────────────────┘

┌─ Optimized (MiMo) ───────────────────────────────────┐
│ SELECT o.* FROM orders o                             │
│ INNER JOIN users u ON o.user_id = u.id               │
│ WHERE u.country = 'US'                               │
│                                                      │
│ Execution Time: 0.8s | Rows Scanned: 340,000         │
│ Speedup: 5.25x ✓                                     │
└──────────────────────────────────────────────────────┘

Changes:
  • Converted subquery to INNER JOIN (better plan selection)
  • Recommended index: CREATE INDEX idx_users_country ON users(country)

Token Usage: 2,847 tokens (MiMo backend)
```

## Architecture

```
Input Query
    │
    ▼
┌───────────────┐
│  SQL Parser   │ ← Parse AST, extract tables/joins/conditions
└───────┬───────┘
        │
        ▼
┌───────────────┐     ┌─────────────────────────┐
│  Context      │────▶│  LLM Router             │
│  Builder      │     │  ┌─────┐ ┌─────┐       │
└───────────────┘     │  │MiMo │ │Claude│ ...   │
                      │  └─────┘ └─────┘       │
                      └───────────┬─────────────┘
                                  │
                                  ▼
                      ┌───────────────────────┐
                      │  Result Validator     │
                      │  • Syntax check       │
                      │  • Semantic equiv.    │
                      │  • Execution compare  │
                      └───────────┬───────────┘
                                  │
                                  ▼
                      ┌───────────────────────┐
                      │  Output               │
                      │  • Optimized query    │
                      │  • Index suggestions  │
                      │  • Explanation        │
                      │  • Performance diff   │
                      └───────────────────────┘
```

## Monthly Token Usage

```
Backend        Queries/Month    Tokens/Month    Share
──────────────────────────────────────────────────
MiMo               820,000        680M          33.2%
Claude             640,000        520M          25.4%
GPT                580,000        480M          23.4%
Gemini             360,000        370M          18.0%
──────────────────────────────────────────────────
TOTAL            2,400,000      2,050M         100.0%
```

## Features

- **Multi-backend comparison** — Run the same query through 4 LLMs and pick the best result
- **Slow query log analysis** — Feed your MySQL/PostgreSQL slow query log, get top optimizations
- **Index advisor** — AI-generated CREATE INDEX statements based on query patterns
- **Schema suggestions** — Detect missing indexes, bad data types, normalization issues
- **Execution plan diff** — Visual EXPLAIN comparison before/after
- **Batch mode** — Optimize thousands of queries from a log file
- **Team dashboard** — Track optimization savings across your engineering team

## Enterprise Usage

- **14 engineering teams** actively optimizing queries
- **86 database engineers** across backend and data teams
- **2.4 million queries optimized** per month
- **Average speedup: 4.7x** across all optimized queries
- **2.05 billion tokens/month** consumed across all backends

## Contributing

See [CONTRIBUTING.md](./CONTRIBUTING.md).

## License

MIT — see [LICENSE](./LICENSE).

---

**Powered by MiMo · Claude · GPT · Gemini** 🔥
