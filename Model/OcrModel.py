import pytesseract 
from PIL import Image
from io import BytesIO

class OcrModel:

    def __init__(self):
        pass

    def getTextImage(self, img):
        try:
            img     =   Image.open(BytesIO(img))
            texto   =   pytesseract.image_to_string(img)
        except Except as e:
            texto   =   str(e)
        finally:
            img.close()
            return  texto

    