from pydantic import BaseModel, Field
from typing import Optional, List, Any

class QueryRequest(BaseModel):
    question: str = Field(..., description="Natural language question about the data")
    dataset: Optional[str] = Field("sample_sales", description="Dataset to query")
    max_steps: int = Field(5, description="Max agentic loop iterations")

class ToolCall(BaseModel):
    tool_name: str
    input: dict
    output: Any

class QueryResponse(BaseModel):
    question: str
    answer: str
    tool_calls: List[ToolCall] = []
    plot_spec: Optional[dict] = None
    confidence: float = Field(..., ge=0.0, le=1.0)
    sources: List[str] = []
