from transformers import pipeline
from loguru import logger
import sys

from internal.config.config import Config
from internal.dto.error import Error

# LLM
class Model:
    def __init__(self, conf: Config):
        self.conf = conf.model_conf
        logger.info("Loading model")

        try:
            self.qa = pipeline("question-answering", model=self.conf.model_name, device=self.conf.device)
        except Exception as e:
            logger.error(f"Error of loading model: {e}")
            sys.exit(1)

        logger.info("LLM loaded successfully")

    # Get answer from LLM
    def get_answer(self, question: str) -> tuple[dict, Error]:
        # Plug
        context = question

        try:
            return self.qa(question, context), Error()
        except Exception as e:
            return None, Error(f"Model error: {e}")

    # Check initialization of LLM
    def check_health(self) -> Error:
        try:
            if hasattr(self, "qa") and self.qa is not None:
                return Error()
            else:
                return Error("Model not initialized")

        except Exception as e:
            return Error(f"Unknown error: {e}")

