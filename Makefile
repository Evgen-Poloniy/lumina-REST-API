.PHONY: all, run, info, install

CONFIG = API_LLM_CONFIG_PATH
CONFIG_PATH = config/config.yaml

all: run

run:
	python3 main.py

install:
	python -m pip install torch
	python -m pip install transformers
	python -m pip install unicorn
	python -m pip install loguru
	python -m pip install fastapi
	python -m pip install abc
	python -m pip install pydantic
	python -m pip install pathlib
	python -m pip install typing
	python -m pip install tqdm

set_env:
	export API_LLM_CONFIG_PATH="config/config.yaml"
	export API_LLM_HOST="localhost"
	export API_LLM_PORT="3505"

info:
	@echo "run api_llm   - '$$ make launch'"
	@echo "install libs  - '$$ make install'"
	@echo "set env       - '$$ make set env'"
