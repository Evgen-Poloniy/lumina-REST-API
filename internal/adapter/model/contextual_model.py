from transformers import pipeline
from loguru import logger
import sys

from internal.adapter.model.model import Model
from internal.config.config import Config
from internal.dto.error import Error
from pkg.storage.context_storage.context_storage import ContextStorage

class ContextModel(Model):
    def __init__(self, context_storage: ContextStorage, conf: Config):
        self.conf = conf.model_conf
        self.context_storage = context_storage

        logger.info("Loading contextual model")

        try:
            self.qa = pipeline(
                "question-answering",
                model=self.conf.model_name,
                device=self.conf.device
            )
        except Exception as e:
            logger.error(f"Error of loading model: {e}")
            sys.exit(1)

        logger.info("LLM loaded successfully")

    # Check initialization of LLM
    def check_health(self) -> Error:
        try:
            if self.qa is not None:
                return None
            else:
                return "Model not initialized"

        except Exception as e:
            return f"Unknown error: {e}"

    def get_answer(self, question: str) -> tuple[dict, Error]:
        try:
            context, error = self.context_storage.get_context()
            if error:
                return None, error

            return self.qa(question, context), None
        except Exception as e:
            return None, f"Model error: {e}"
