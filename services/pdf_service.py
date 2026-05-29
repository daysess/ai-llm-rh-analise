from pypdf import PdfReader
import tempfile
import os

async def extrair_texto_pdf(file):

    temp = tempfile.NamedTemporaryFile(delete=False)

    content = await file.read()

    temp.write(content)
    temp.close()

    reader = PdfReader(temp.name)

    texto = ""

    for page in reader.pages:
        texto += page.extract_text()

    os.unlink(temp.name)

    return texto