from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse
from pydantic import ValidationError
import logging


def register_exception_handlers(app):
    @app exception_handler(HTTPException)
    async def http_exception(request: Request, exc: HTTPException):
        return await JSONResponse({"error_code": exc.status_code, "message": exc.detail}, status_code=exc.status_code)

    @app exception_handler(ValidationError)
    async def validation_exception(request: Request, exc: ValidationError):
        return await JSONResponse({"error_code": "validation_error", "message": exc.errors()

    @ app exception_handler(Exception)
    async def general_exception(request: Request, exc: Exception):
        logging exception("Unhandled exception", exc_info=exc)
        return await JSONResponse({"error_code": "internal_error", "message": "An unexpected error occurred."}, status_code=500)
