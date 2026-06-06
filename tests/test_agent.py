import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from app.tools import query_csv, summarize_data, plot_spec
from app.evaluator import score_relevance

def test_query_csv_basic():
    result = query_csv("sample_sales")
    assert "rows" in result and result["rows"] > 0

def test_query_csv_filter():
    result = query_csv("sample_sales", filter_expr="revenue > 15000")
    assert result["rows"] < 10

def test_summarize_data():
    data = {"rows": 5, "sample": [{"product": "Widget A", "revenue": 12500}]}
    summary = summarize_data(data, "top products")
    assert "Widget A" in summary

def test_plot_spec():
    spec = plot_spec("bar", "product", "revenue", "Revenue", [{"product": "A", "revenue": 100}])
    assert spec["mark"] == "bar" and "$schema" in spec

def test_evaluator_relevance():
    score = score_relevance("Widget A had highest revenue", "which product had highest revenue")
    assert score > 0.3
