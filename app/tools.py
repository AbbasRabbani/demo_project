import pandas as pd
from pathlib import Path
from typing import Optional

DATA_DIR = Path(__file__).parent.parent / "data"

def query_csv(dataset: str, filter_expr: Optional[str] = None, columns: Optional[list] = None) -> dict:
    """Query a CSV dataset with optional pandas filter expression."""
    path = DATA_DIR / f"{dataset}.csv"
    if not path.exists():
        return {"error": f"Dataset {dataset} not found"}
    df = pd.read_csv(path)
    if filter_expr:
        try:
            df = df.query(filter_expr)
        except Exception as e:
            return {"error": f"Filter error: {e}"}
    if columns:
        df = df[[c for c in columns if c in df.columns]]
    return {
        "rows": len(df),
        "columns": list(df.columns),
        "sample": df.head(10).to_dict(orient="records"),
    }

def summarize_data(data: dict, focus: str) -> str:
    rows = data.get("rows", 0)
    sample = data.get("sample", [])
    if not sample:
        return f"No data found. Total rows: {rows}."
    lines = [f"Found {rows} records. Sample:"]
    for i, row in enumerate(sample[:5], 1):
        lines.append(f"  {i}. {row}")
    lines.append(f"Focus: {focus}")
    return "\n".join(lines)

def plot_spec(chart_type: str, x_field: str, y_field: str, title: str, data: list) -> dict:
    return {
        "$schema": "https://vega.github.io/schema/vega-lite/v5.json",
        "title": title,
        "mark": chart_type,
        "encoding": {
            "x": {"field": x_field, "type": "nominal"},
            "y": {"field": y_field, "type": "quantitative"}
        },
        "data": {"values": data[:20]}
    }

TOOLS = {"query_csv": query_csv, "summarize_data": summarize_data, "plot_spec": plot_spec}
