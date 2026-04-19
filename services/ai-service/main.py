from fastapi import FastAPI, File, UploadFile, HTTPException
import pytesseract
from PIL import Image
import io
import logging

# Configuración de logs para ver qué pasa en la consola de Docker
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="VaultPR OCR Engine")

@app.get("/")
async def health_check():
    return {"status": "ready", "engine": "Tesseract OCR", "version": "8.5-compatible"}

@app.post("/ocr/process")
async def process_image(file: UploadFile = File(...)):
    # 1. Validar que sea una imagen
    if not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="El archivo debe ser una imagen")

    try:
        # 2. Leer la imagen desde el stream de bytes
        contents = await file.read()
        image = Image.open(io.BytesIO(contents))

        # 3. Pre-procesamiento básico (Convertir a escala de grises para mejor lectura)
        image = image.convert('L')

        # 4. Ejecutar el OCR
        custom_config = r'--oem 3 --psm 6'
        text = pytesseract.image_to_string(image, config=custom_config)

        logger.info(f"Procesada imagen: {file.filename}")

        return {
            "success": True,
            "filename": file.filename,
            "detected_text": text.strip(),
            "provider": "Tesseract-OCR"
        }

    except Exception as e:
        logger.error(f"Error procesando OCR: {str(e)}")
        return {
            "success": False,
            "error": str(e)
        }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8080)