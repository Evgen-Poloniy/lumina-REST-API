from abc import ABC, abstractmethod

from internal.dto.error import Error

# Context database
# Abstract class for context for LLM
class ContextStorage(ABC):
    @abstractmethod
    def get_context(self) -> tuple[str, Error]:
        pass
