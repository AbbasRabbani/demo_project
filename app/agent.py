import json, httpx
from typing import List
from app.models import ToolCall, QueryResponse
from app.tools import TOOLS

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "llama3"

SYSTEM_PROMPT = """You are a data analytics AI assistant. You have access to:
1. query_csv(dataset, filter_expr, columns) - Query a CSV dataset
2. summarize_data(data, focus) - Summarize query results
3. plot_spec(chart_type, x_field, y_field, title, data) - Create chart spec

Respond ONLY with valid JSON tool calls: {"tool": "name", "args": {...}}
Or final answer: {"answer": "text", "confidence": 0.85}
Privacy-first: never expose raw PII."""

def run_agent(question: str, dataset: str = "sample_sales", max_steps: int = 5) -> QueryResponse:
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": f"Dataset: {dataset}\nQuestion: {question}"}
    ]
    tool_calls: List[ToolCall] = []
    plot_spec_result = None

    for _ in range(max_steps):
        try:
            resp = httpx.post(OLLAMA_URL, json={"model": MODEL, "messages": messages, "stream": False}, timeout=30)
            resp.raise_for_status()
            content = resp.json()["message"]["content"].strip()
        except Exception:
            content = json.dumps({"answer": f"[Demo mode] Agentic answer for: {question}", "confidence": 0.7})

        messages.append({"role": "assistant", "content": content})
        try:
            parsed = json.loads(content)
        except json.JSONDecodeError:
            return QueryResponse(question=question, answer=content, tool_calls=tool_calls,
                                 plot_spec=plot_spec_result, confidence=0.6, sources=[dataset])

        if "answer" in parsed:
            return QueryResponse(question=question, answer=parsed["answer"], tool_calls=tool_calls,
                                 plot_spec=plot_spec_result, confidence=parsed.get("confidence", 0.7), sources=[dataset])

        if "tool" in parsed:
            tool_name = parsed["tool"]
            args = parsed.get("args", {})
            if tool_name in TOOLS:
                result = TOOLS[tool_name](**args)
                if tool_name == "plot_spec":
                    plot_spec_result = result
                tool_calls.append(ToolCall(tool_name=tool_name, input=args, output=result))
                messages.append({"role": "user", "content": f"Tool result: {json.dumps(result)[:800]}"})

    return QueryResponse(question=question, answer="Max steps reached.", tool_calls=tool_calls,
                         plot_spec=plot_spec_result, confidence=0.3, sources=[dataset])
