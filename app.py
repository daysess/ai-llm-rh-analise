from fastapi import FastAPI, UploadFile, File
from services.pdf_service import extrair_texto_pdf
from services.llm_service import analisar_curriculo

app = FastAPI()

@app.post("/curriculo")
async def curriculo(file: UploadFile = File(...)):

    texto = await extrair_texto_pdf(file)

    resultado = analisar_curriculo(texto)

    return resultado


## python3 -m venv .venv
## source .venv/bin/activate
## Para executar: uvicorn app:app --reload --port 8080