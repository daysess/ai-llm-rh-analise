from langchain_groq import ChatGroq
from langchain.prompts import ChatPromptTemplate
import json
from dotenv import load_dotenv
import os
from langchain_groq import ChatGroq
from langchain.prompts import ChatPromptTemplate

load_dotenv()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY")
)

prompt = ChatPromptTemplate.from_template("""
Você é um especialista em RH.

Extraia os dados do currículo e retorne JSON válido.

Currículo:
{texto}
""")

def analisar_curriculo(texto):

    chain = prompt | llm

    resposta = chain.invoke({
        "texto": texto
    })

    conteudo = resposta.content.strip()

    # encontra início e fim do JSON
    inicio = conteudo.find("{")
    fim = conteudo.rfind("}") + 1

    json_string = conteudo[inicio:fim]

    return json.loads(json_string)