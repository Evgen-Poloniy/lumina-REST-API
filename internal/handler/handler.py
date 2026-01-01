from fastapi import FastAPI, Request
from datetime import datetime
import asyncio

from internal.config.config import Config
from internal.service.service import Service
from internal.dto.request import RequestData, RequestDataFull
from internal.dto.response import json_data_resp, json_err_resp
from pkg.logger.logger import logEvent, logError

# Http handler
class Handler:
    def __init__(self, app: FastAPI, service: Service, conf: Config | None = None):
        self.db_is_on = conf.database_conf.db_is_on
        self.app = app
        self.service = service

    def init_routes(self):
        self.app.get("/health")(self.check_health)
        self.app.post("/requests/make_request")(self.make_request)

        self.app.post("/async_requests/make_request")(self.make_async_request)
        self.app.get("/async_requests/get_answer/{answer_uuid}")(self.get_answer)

    # GET /health | Endpoint for checking health of LLM and database
    async def check_health(self, req: Request):
        model_error, repos_error = self.service.check_health()

        status_code = 200
        status = "service is available"
        model_status = "available"
        model_details = "model is available"
        repos_status = "available"
        repos_details = "database is available"

        if model_error:
            model_status = "unavailable"
            model_details = model_error
            status_code = 503

        if repos_error:
            if self.db_is_on:
                repos_status = "unavailable"
                repos_details = repos_error
                status_code = 503
            else:
                repos_status = "disabled"
                repos_details = "database is disabled"

        if status_code != 200:
            status = "service is not available"

        content={
            "status_code": status_code,
            "status": status,
            "components": {
                "model": {
                    "status": model_status,
                    "details": model_details
                },
                "database": {
                    "status": repos_status,
                    "details": repos_details
                }
            },
            "timestamp": str(datetime.now().isoformat(timespec='seconds'))
        }

        logEvent(req, "check health of LLM and database", status_code)
        return json_data_resp(content, status_code)

    # POST /make_request | Endpoint for making request to LLM
    async def make_request(self, reqData: RequestData, req: Request):
        if reqData.question == "":
            status_code = 400
            message = "missing value of field 'question'"
            logError(req, "request to LLM", status_code, message)
            return json_err_resp(status_code, message)

        result, error = self.service.get_answer(reqData.question)
        if error:
            status_code = 500
            logError(req, "request to LLM", status_code, error)
            return json_err_resp(status_code, error)

        content={
            "answer": result["answer"],
        }

        logEvent(req, "request to LLM", 200)
        return json_data_resp(content, 200)

    # POST /make_async_request | Endpoint for making async request to LLM
    async def make_async_request(self, reqData: RequestDataFull, req: Request):
        if not self.db_is_on:
            message = "service is not available"
            logError(req, "async request to LLM", 503, message)
            return json_err_resp(503, message)

        if reqData.answer_uuid == "":
            status_code = 400
            message = "missing value of field 'answer_uuid'"
            logError(req, "async request to LLM", status_code, message)
            return json_err_resp(status_code, message)

        if reqData.question == "":
            status_code = 400
            message = "missing value of field 'question'"
            logError(req, "async request to LLM", status_code, message)
            return json_err_resp(status_code, message)

        error = self.service.check_record(reqData.answer_uuid)
        if error:
            content={
                "answer_uuid": reqData.answer_uuid,
                "status": "cancelled",
                "error": error
            }
            status_code = 409
            logError(req, "async request to LLM", status_code, error)
            return json_err_resp(status_code, error)

        async def background_task():
            error = await self.service.get_async_answer(
                answer_uuid=reqData.answer_uuid,
                question=reqData.question
            )
            if error:
                logError(req, "async request to LLM", 500, error)
            else:
                logEvent(req, "async request to LLM", 200)

        asyncio.create_task(background_task())

        content={
            "answer_uuid": reqData.answer_uuid,
            "status": "processing"
        }

        status_code = 202
        logEvent(req, "async request to LLM", status_code)
        return json_data_resp(content, status_code)


    async def get_answer(self, answer_uuid: str, req: Request):
        if not self.db_is_on:
            status_code = 503
            message = "service is not available"
            logError(req, "get answer from database", status_code, message)
            return json_err_resp(status_code, message)

        if answer_uuid == "":
            status_code = 400
            message = "missing value of field 'answer_uuid'"
            logError(req, "get answer from database", status_code, message)
            return json_err_resp(status_code, message)

        answer, error = self.service.get_answer_db(answer_uuid=answer_uuid)
        if error:
            status_code = 500
            logError(req, "get answer from database", status_code, error)
            return json_err_resp(status_code, error)

        if answer == "":
            status_code = 404
            message = f"record with answer_uuid: {answer_uuid} not found"
            logError(req, "get answer from database", status_code, message)
            return json_err_resp(status_code, message)

        content={
            "answer_uuid": answer_uuid,
            "answer": answer
        }

        status_code = 200
        logEvent(req, "get answer from database", status_code)
        return json_data_resp(content, status_code)
