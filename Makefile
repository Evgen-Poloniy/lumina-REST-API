all: run

run:
	uvicorn src.main:app --no-access-log --host localhost --port 5600 --workers 4

install:
	pip install -r requirements.txt
	pip install uvicorn

build-image:
	docker build -t lumina-rest-api-image .

run-container:
	docker run --name lumina-rest-api \
		-v "$PWD/config:/lumina-platform/config" \
		--env-file config/.env \
		-p 8080:8080 \
		lumina-rest-api-image

.PHONY: all, run, install, build-image, run-container
