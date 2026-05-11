# Contributing to QueryForge

Thanks for your interest!

## Setup

```bash
git clone https://github.com/rima5454/queryforge.git
cd queryforge
pip install -e ".[dev]"
```

## Adding a New LLM Backend

1. Create `src/engines/your_backend.py`
2. Inherit from `BaseEngine`
3. Implement `optimize(query, context)` method
4. Register in `src/engines/__init__.py`
5. Add tests in `tests/test_engines.py`

## Code Style

- Python 3.10+, type hints required
- Ruff for linting
- Test coverage > 85%
