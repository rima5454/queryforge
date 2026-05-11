# QueryForge Architecture

## Multi-Backend Design

QueryForge supports 4 LLM backends that can be used independently or together:

1. **MiMo** — Best for complex JOINs and subquery flattening
2. **Claude** — Best for CTE rewriting and readability
3. **GPT** — Best for index suggestions and schema advice
4. **Gemini** — Best for execution plan analysis

## Query Flow

```
Input SQL → Parser → Context Builder → LLM Router → Validator → Output
```

## Token Budget (Monthly: 2.05B)

- MiMo: 680M (33.2%)
- Claude: 520M (25.4%)
- GPT: 480M (23.4%)
- Gemini: 370M (18.0%)
