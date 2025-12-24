from pydantic import BaseModel

# Class for parsing requests to LLM in JSON format
class RequestData(BaseModel):
    question: str

# Class for parsing async requests to LLM in JSON format
class RequestDataFull(BaseModel):
    answer_uuid: str
    question: str
