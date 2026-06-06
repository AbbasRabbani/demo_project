# Agentic Analytics Demo

A privacy-first agentic AI system that answers natural-language questions about structured data — built as a demonstration of the architecture used in enterprise AI analytics platforms.

**Stack:** Python · FastAPI · Ollama (Llama 3) · LangChain · Pydantic · Docker

---

## What It Does

Ask questions like:
- *"Which customers had the highest churn risk last quarter?"*
- *"Summarize the anomalies in the sales data for Q1."*
- *"What were the top 3 reasons for support ticket escalations?"*

The agent:
1. Parses the question using an LLM with tool-calling
2. Selects the right data query tool (SQL, CSV, or mock API)
3. Executes the query through a secure compute layer
4. Returns a structured answer with a visualization spec

---

## Architecture

```
User Query
    │
    ▼
FastAPI /query endpoint
    │
    ▼
LangChain Agent (tool-use loop)
    ├── tool: query_sql()       → PostgreSQL / SQLite
    ├── tool: query_csv()       → Pandas DataFrame
    ├── tool: summarize_data()  → LLM summarization
    └── tool: plot_spec()       → Vega-Lite chart spec
    │
    ▼
Ollama (Llama 3 / Mistral) — self-hosted, no data leaves the system
    │
    ▼
Structured JSON response + visualization spec
```

---

## Quick Start

```bash
# 1. Start Ollama and pull model
ollama pull llama3

# 2. Run with Docker Compose
docker-compose up --build

# 3. Query the agent
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"question": "What are the top 5 products by revenue this month?"}'
```

---

## Project Structure

```
cognitx-demo/
├── app/
│   ├── main.py            # FastAPI app & /query endpoint
│   ├── agent.py           # LangChain agentic loop
│   ├── tools.py           # Tool definitions (SQL, CSV, plot)
│   ├── models.py          # Pydantic request/response schemas
│   └── evaluator.py       # RAG-based answer quality evaluator
├── data/
│   └── sample_sales.csv   # Sample dataset for demo
├── tests/
│   └── test_agent.py      # Unit tests for tools and agent
├── docker-compose.yml
├── Dockerfile
└── requirements.txt
```

---

## Key Design Decisions

- **Privacy-first**: Ollama runs entirely on-prem. No data sent to external APIs.
- **Tool-use pattern**: Agent decides which tool to call based on question type — not hardcoded routing.
- **Pydantic throughout**: All inputs/outputs are typed and validated.
- **Evaluation built-in**: `evaluator.py` scores answer faithfulness and relevance against the source data.

---

## Relevance to CognitX

This demo mirrors the core architecture of CognitX's AI advisor:
- Natural language → tool-calling → data query → structured answer
- Self-hosted LLM deployment (Ollama)
- FastAPI microservice with clean Pydantic interfaces
- Privacy-by-design (no external API calls for sensitive data)

Built by [Abbas Abbas](https://github.com/AbbasRabbani) · DFKI Kaiserslautern
