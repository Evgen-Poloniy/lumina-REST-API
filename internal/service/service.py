from internal.adapter.model.model import Model
from internal.adapter.repository.repository import Repository
from internal.config.config import Config
from internal.dto.error import Error

# Business logic (service layer)
class Service:
    def __init__(
            self,
            model: Model,
            repository: Repository | None = None,
            conf: Config | None = None,
        ):
        self.model = model
        self.repository = repository
        self.db_is_on = conf.database_conf.db_is_on

    # Get answer from LLM
    def get_answer(self, question: str) -> tuple[dict, Error]:
        return self.model.get_answer(question)

    # Get async answer from LLM
    async def get_async_answer(self, answer_uuid: str, question: str) -> Error:
        answer, error = self.model.get_answer(question)
        if error:
            return error

        return self.repository.send_to_db(answer_uuid=answer_uuid, answer=answer)

    # Get answer by answer_uuid
    def get_answer_db(self, answer_uuid: str):
        return self.repository.get_answer_db(answer_uuid=answer_uuid)

    # Check connection with database
    def check_health(self) -> tuple[Error, Error]:
        if self.db_is_on:
            return self.model.check_health(), self.repository.ping()
        else:
            return self.model.check_health(), "database is disabled"

    # Check record in database by answer_uuid
    def check_record(self, answer_uuid: str) -> Error:
        return self.repository.check_record(answer_uuid)
