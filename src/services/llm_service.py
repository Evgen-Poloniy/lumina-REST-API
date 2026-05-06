from abc import ABC, abstractmethod

# Business logic (service layer)
class LLMService(ABC):
    # Get answer from LLM
    @abstractmethod
    async def get_answer(self, question: str) -> str:
        raise NotImplementedError
