from abc import ABC, abstractmethod

# Abstract class LLM context repository
class ContextRepository(ABC):
    # Get context from repository
    @abstractmethod
    async def get_context(self) -> str:
        raise NotImplementedError
