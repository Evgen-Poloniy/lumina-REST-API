from loguru import logger
import sys

from internal.adapter.model.contextual_model import ContextModel
from internal.adapter.model.generative_model import GenerativeModel
from internal.adapter.model.model import Model
from internal.config.config import Config
from pkg.storage.context_storage.context_localstorage import ContextLocalstorage

# LLM fabric
def get_model(conf: Config) -> Model:
    try:
        if conf.model_conf.model_type == "generative":
            return GenerativeModel(conf)

        elif conf.model_conf.model_type == "contextual":
            if conf.model_conf.context_name == "localstorage":
                context_storage = ContextLocalstorage(conf.model_conf)

                return ContextModel(context_storage=context_storage, conf=conf)
            else:
                raise NotImplemented("This type of context storage is not implemented")
        else:
            raise ValueError("Unacceptable type of LLM")

    except Exception as e:
        logger.error(e)
        sys.exit(1)


