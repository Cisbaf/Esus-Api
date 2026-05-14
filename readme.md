# README.md

# e-SUS Proxy API

Projeto backend em Python utilizando FastAPI para atuar como intermediário entre um frontend Vite buildado e uma API externa autenticada via Basic Auth.

O sistema recebe requisições JSON do frontend, encaminha para a API configurada e retorna a resposta ao cliente.

---

## 📁 Estrutura do Projeto

```bash
.
├── main.py
├── controller.py
├── api_service.py
├── routes.py
├── requirements.txt
├── .env
├── dist/
│   ├── index.html
│   └── assets/
```

---

## 🚀 Tecnologias Utilizadas

* Python
* FastAPI
* Requests
* python-dotenv
* Vite (frontend buildado)

---

## ⚙️ Como Funciona

O projeto possui:

* Um frontend estático buildado com Vite dentro da pasta `dist`
* Uma API FastAPI responsável por:

  * Servir os arquivos estáticos do frontend
  * Receber requisições JSON
  * Encaminhar os dados para uma API externa
  * Autenticar utilizando Basic Auth

---

# 📦 Instalação

## 1. Clone o repositório

```bash
git clone <URL_DO_REPOSITORIO>
cd <NOME_DO_PROJETO>
```

---

## 2. Crie um ambiente virtual

### Linux / Mac

```bash
python3 -m venv venv
source venv/bin/activate
```

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

---

## 3. Instale as dependências

O projeto possui um arquivo `requirements.txt` na raiz.

```bash
pip install -r requirements.txt
```

---

## 4. Configure as variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto:

```env
API_URL=https://api.exemplo.com
API_USERNAME=usuario
API_PASSWORD=senha
```

---

# ▶️ Executando o Projeto

Execute o servidor FastAPI:

```bash
uvicorn main:app --reload
```

A aplicação estará disponível em:

```bash
http://localhost:8000
```

---

# 🔌 Endpoints

## POST `/json`

Recebe um JSON do frontend e encaminha para a API externa configurada.

### Exemplo de requisição

 {
    "size": 1,
    "query": {
        "match_all": {}
    }
}

---

# 🧠 Arquitetura

## `main.py`

Responsável por:

* Inicializar variáveis de ambiente
* Instanciar o controller
* Configurar a aplicação FastAPI
* Servir os arquivos do frontend Vite buildado

---

## `controller.py`

Implementa o padrão Singleton para garantir apenas uma instância do controller.

Responsável por:

* Receber os dados
* Chamar o service
* Retornar o JSON da API externa

---

## `api_service.py`

Responsável pela comunicação com a API externa utilizando:

* `requests`
* `HTTPBasicAuth`

---

## `routes.py`

Define os endpoints da aplicação.

Atualmente possui:

* `POST /json`

---

## `dist/`

Contém o frontend buildado com Vite.

Arquivos servidos:

* `index.html`
* `assets/`

---

# 📌 Observações

* O frontend precisa estar buildado dentro da pasta `dist`
* As credenciais da API devem ser configuradas no `.env`
* O projeto utiliza Basic Authentication para comunicação externa

---

# 📄 Licença

Este projeto está sob a licença MIT.
