from transformers import pipeline
from loguru import logger
import sys

from internal.adapter.model.model import Model
from internal.config.config import Config
from internal.dto.error import Error

class GenerativeModel(Model):
    def __init__(self, conf: Config):
        self.conf = conf.model_conf

        logger.info("Loading generative model")

        try:
            self.generator = pipeline("text-generation", model=self.conf.model_name, device=self.conf.device)
        except Exception as e:
            logger.error(f"Error of loading model: {e}")
            sys.exit(1)

        logger.info("LLM loaded successfully")

    # Check initialization of LLM
    def check_health(self) -> Error:
        try:
            if self.generator is not None:
                return None
            else:
                return "Model not initialized"

        except Exception as e:
            return f"Unknown error: {e}"

    def get_answer(self, question: str) -> tuple[dict, Error]:
        try:
            result = self.generator(question)
            return result[0], None

        except Exception as e:
            return None, f"Model error: {e}"
