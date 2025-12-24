all: run

run:
	python3 main.py

install:
	python -m pip install -r requirements.txt

build-image:
	docker build -t lumina-rest-api-image .

run-container:
	docker run --name lumina-rest-api \
		-v "$PWD/config:/lumina-platform/config" \
		--env-file config/.env \
		-p 8080:8080 \
		lumina-rest-api-image

.PHONY: all, run, install, build-image, run-container
