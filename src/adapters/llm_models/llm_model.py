from abc import ABC, abstractmethod

# LLM
# Abstract class for LLM
class LLMModel(ABC):
    # Get answer from LLM
    @abstractmethod
    async def get_answer(self, question: str, context: str) -> str:
        raise NotImplementedError
