from src.adapters.llm_models.llm_model import LLMModel
from src.adapters.repositories.repository import ContextRepository

# Business logic (service layer)
class Service:
    def __init__(
            self,
            model: LLMModel,
            repository: ContextRepository,
        ):
        self.model = model
        self.repository = repository


    # Get answer from LLM
    async def get_answer(self, question: str) -> str:
        context = await self.repository.get_context()

        return await self.model.get_answer(question, context)
