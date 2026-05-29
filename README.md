# RH AI - API de Análise de Currículos com LLM

API desenvolvida com Python, FastAPI e LangChain para análise automatizada de currículos utilizando modelos de linguagem (LLMs).

O projeto recebe arquivos PDF via endpoint HTTP, extrai o conteúdo textual do currículo e utiliza IA generativa para retornar os dados estruturados em formato JSON.

---

# Tecnologias Utilizadas

* Python 3.12
* FastAPI
* LangChain
* Groq API
* Uvicorn
* PyPDF
* Python-dotenv

---

# Funcionalidades

* Upload de currículo PDF
* Extração automática de texto
* Integração com LLM
* Retorno estruturado em JSON
* API REST
* Documentação automática Swagger

---

# Estrutura do Projeto

```bash
rh_ai/
│
├── app.py
├── requirements.txt
├── .env
│
├── services/
│   ├── pdf_service.py
│   └── llm_service.py
│
└── uploads/
```

---

# Como Executar o Projeto

## 1. Clonar o repositório

```bash
git clone https://github.com/seu-usuario/rh_ai.git
```

## 2. Entrar na pasta

```bash
cd rh_ai
```

## 3. Criar ambiente virtual

```bash
python3 -m venv .venv
```

## 4. Ativar ambiente virtual

Linux / Ubuntu:

```bash
source .venv/bin/activate
```

## 5. Instalar dependências

```bash
pip install -r requirements.txt
```

---

# Configuração da API KEY

Crie um arquivo `.env` na raiz do projeto:

```env
GROQ_API_KEY=sua_api_key
```

---

# Executar a aplicação

```bash
uvicorn app:app --reload --port 8080
```

A API ficará disponível em:

```bash
http://localhost:8080
```

---

# Swagger

Documentação automática:

```bash
http://localhost:8080/docs
```

---

# Endpoint Principal

## POST /curriculo

Recebe um currículo em PDF e retorna os dados estruturados em JSON.

### Exemplo no Postman

Método:

```http
POST
```

URL:

```http
http://localhost:8080/curriculo
```

Body:

* form-data

Campo:

| KEY  | TYPE |
| ---- | ---- |
| file | File |

---

# Exemplo de Retorno

```json
{
  "nome": "Thomas A. Anderson",
  "contato": {
    "email": "thomas.anderson@email.com"
  },
  "habilidadesTecnicas": {
    "linguagens": [
      "Python",
      "JavaScript",
      "SQL"
    ]
  }
}
```

---

# Objetivo do Projeto

Este projeto foi desenvolvido como prática de estudos em:

* LLMs
* Engenharia de Prompt
* APIs com IA
* LangChain
* FastAPI
* Aplicações de RH com Inteligência Artificial

---

# Melhorias Futuras

* Matching entre currículo e vaga
* Ranking de candidatos
* Extração OCR
* Docker
* Deploy em nuvem
* Banco de dados
* Frontend web

---

# Autor
Curso: IAExpert Academy - LLM e Agentes de IA
Desenvolvido por Dayse Soares Santos.
