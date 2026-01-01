from abc import ABC, abstractmethod

from internal.dto.error import Error

# LLM
# Abstract class for LLM
class Model(ABC):
    # Get answer from LLM
    @abstractmethod
    def get_answer(self, question: str) -> tuple[dict, Error]:
        pass

    # Check initialization of LLM
    @abstractmethod
    def check_health(self) -> Error:
        pass
