from fastapi.responses import JSONResponse
from fastapi.routing import APIRouter
from Model.OcrModel import OcrModel
from fastapi import File, UploadFile

routingOCR =    APIRouter(
    prefix='/OCR',
    tags=['OCR']
)


@routingOCR.post('/ocrImagen')
async def ocrImagen(file: UploadFile = File(...)):

    file    =   await file.read()
    ocr     =   OcrModel()
    texto   =   ocr.getTextImage(file)
    return JSONResponse(status_code= 200, content= {'res':texto})