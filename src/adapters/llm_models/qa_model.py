from transformers import pipeline

from src.adapters.llm_models.llm_model import LLMModel
from src.core.config import LLMConfig
from src.errors.llm_error import LLMError

class QAModel(LLMModel):
    def __init__(self, config: LLMConfig):
        try:
            self.qa = pipeline(
                "question-answering",
                model=config.model,
                device=config.device
            )
        except Exception as e:
            raise LLMError(str(e))


    async def get_answer(self, question: str, context: str) -> str:
        try:
            return self.qa(question=question, context=context)['answer']

        except Exception as e:
            raise LLMError(str(e))
