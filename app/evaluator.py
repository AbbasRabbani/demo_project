import re

def score_faithfulness(answer: str, source_data: dict) -> float:
    source_values = {str(v).lower() for row in source_data.get("sample", []) for v in row.values()}
    answer_words = set(re.findall(r'\b\w+\b', answer.lower()))
    overlap = answer_words & source_values
    return min(1.0, len(overlap) / max(len(answer_words) * 0.1, 1))

def score_relevance(answer: str, question: str) -> float:
    q_words = set(re.findall(r'\b\w{4,}\b', question.lower()))
    a_words = set(re.findall(r'\b\w{4,}\b', answer.lower()))
    return min(1.0, len(q_words & a_words) / max(len(q_words), 1))

def evaluate(answer: str, question: str, source_data: dict) -> dict:
    f = score_faithfulness(answer, source_data)
    r = score_relevance(answer, question)
    return {"faithfulness": round(f, 3), "relevance": round(r, 3), "overall": round((f + r) / 2, 3)}
