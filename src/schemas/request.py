from pydantic import BaseModel, Field

# Class for parsing requests to LLM in JSON format
class LLMRequest(BaseModel):
    question: str = Field(..., min_length=1)
