from fastapi import APIRouter
from EndPoints.OcrTesseract import routingOCR

api_router  =   APIRouter()
api_router.include_router(routingOCR)