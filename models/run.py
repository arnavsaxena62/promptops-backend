from datetime import datetime
from pydantic import BaseModel


class Run(BaseModel):
    model_name: str
    response_text: str
    latency_ms: float
    input_tokens: int
    output_tokens: int
    cost_usd: float
    timestamp: datetime
    error: str | None = None
