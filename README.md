# HelpDesk Pro

Sistema de gerenciamento de chamados de suporte técnico, desenvolvido para organizar solicitações, acompanhar seu andamento e manter os registros em um banco de dados PostgreSQL.

O projeto disponibiliza uma API REST construída com **Python e FastAPI**, com operações para cadastrar, consultar, atualizar e excluir chamados.

## Objetivo

O HelpDesk Pro tem como objetivo oferecer uma base simples e organizada para o gerenciamento de chamados de TI. A aplicação permite registrar problemas relatados, definir prioridades e acompanhar o status de cada atendimento.

## Funcionalidades

- Cadastro de chamados com título, descrição do problema e prioridade.
- Listagem de todos os chamados cadastrados.
- Consulta de um chamado específico pelo identificador.
- Atualização do status de atendimento.
- Exclusão de chamados.
- Persistência dos dados em PostgreSQL.
- Documentação interativa dos endpoints por meio do Swagger UI.

## Tecnologias utilizadas

| Tecnologia | Utilização |
|---|---|
| Python | Linguagem principal do projeto |
| FastAPI | Construção da API REST |
| Uvicorn | Servidor ASGI para executar a aplicação |
| PostgreSQL | Banco de dados relacional |
| SQLAlchemy | Mapeamento objeto-relacional (ORM) |
| Psycopg | Driver de conexão com PostgreSQL |
| Pydantic | Validação e estruturação dos dados |
| python-dotenv | Carregamento de variáveis de ambiente |

## Estrutura do projeto

```text
HelpDesk-Pro/
├── backend/
│   └── app/
│       ├── __init__.py
│       ├── database.py
│       ├── init_db.py
│       ├── main.py
│       └── models.py
├── .gitignore
├── .env                 # Criado localmente; não deve ser enviado ao Git
├── README.md
└── requirements.txt
```

### Organização dos arquivos

- **main.py:** inicialização da aplicação FastAPI, definição dos endpoints e regras das operações de chamados.
- **database.py:** configuração da conexão com PostgreSQL e criação da sessão do SQLAlchemy.
- **models.py:** definição do modelo de dados utilizado para representar os chamados.
- **init_db.py:** criação das tabelas no banco de dados a partir dos modelos definidos.

## Modelo de chamado

Cada chamado possui os seguintes campos:

| Campo | Descrição |
|---|---|
| `id` | Identificador único gerado pelo banco de dados |
| `titulo` | Título resumido do chamado |
| `motivo` | Descrição do problema informado |
| `prioridade` | Nível de prioridade do atendimento |
| `status` | Situação atual do chamado |

### Prioridades disponíveis

- `baixa`
- `media`
- `alta`
- `critica`

### Status disponíveis

- `aberto`
- `em_atendimento`
- `resolvido`

## Endpoints da API

A API utiliza o prefixo `/tickets` para as operações de gerenciamento de chamados.

| Método | Rota | Descrição |
|---|---|---|
| GET | `/` | Retorna uma mensagem de boas-vindas |
| GET | `/tickets` | Lista todos os chamados |
| GET | `/tickets/{ticket_id}` | Consulta um chamado pelo ID |
| POST | `/tickets` | Cadastra um novo chamado |
| PUT | `/tickets/{ticket_id}` | Atualiza o status de um chamado |
| DELETE | `/tickets/{ticket_id}` | Exclui um chamado |

### Exemplo: cadastrar um chamado

Requisição para `POST /tickets`:

```json
{
  "titulo": "Computador não liga",
  "motivo": "A máquina não apresenta sinal de energia.",
  "prioridade": "alta"
}
```

Ao cadastrar, o chamado é criado inicialmente com o status `aberto`.

### Exemplo: atualizar o status

Requisição para `PUT /tickets/1`:

```json
{
  "status": "em_atendimento"
}
```

> **Observação:** as rotas de consulta, atualização e exclusão utilizam o ID do chamado. Quando o registro solicitado não existe, a API retorna uma resposta HTTP 404.

## Como executar o projeto

### 1. Pré-requisitos

Antes de começar, instale:

- Python;
- PostgreSQL;
- Git.

### 2. Clonar o repositório

```bash
git clone https://github.com/marcosguilherme075-netizen/HelpDesk-Pro.git
cd HelpDesk-Pro
```

### 3. Criar e ativar o ambiente virtual

No Git Bash:

```bash
python -m venv .venv
source .venv/Scripts/activate
```

No PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 4. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 5. Configurar as variáveis de ambiente

Crie um arquivo chamado `.env` na raiz do projeto e configure a variável de conexão com o PostgreSQL:

```env
DATABASE_URL=postgresql+psycopg://USUARIO:SENHA@localhost:5432/NOME_DO_BANCO
```

Substitua os valores de exemplo pelos dados do seu banco local. **Não compartilhe nem envie o arquivo `.env` para o GitHub**, pois ele pode conter credenciais.

### 6. Criar as tabelas

Com o PostgreSQL em execução e o arquivo `.env` configurado, execute na raiz do projeto:

```bash
python -m app.init_db
```

### 7. Iniciar a API

Ainda na raiz do projeto, execute:

```bash
python -m uvicorn app.main:app --reload --app-dir backend
```

A API ficará disponível localmente em:

- API: http://127.0.0.1:8000
- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

A documentação interativa permite visualizar e testar as rotas diretamente pelo navegador.

## Tratamento de erros

A API utiliza respostas HTTP apropriadas para situações comuns. Por exemplo, quando um chamado solicitado por ID não é encontrado, retorna **404 – Not Found**. Os dados enviados também são validados pelo FastAPI e pelo Pydantic.

## Colaboradores

Projeto desenvolvido em colaboração por:

- **Guilherme Marcos** — [GitHub](https://github.com/marcosguilherme075-netizen)
- **Victor Gabriel** — [GitHub](https://github.com/VictorGang8)

## Status do projeto

O HelpDesk Pro está em desenvolvimento. Esta documentação descreve a estrutura e as funcionalidades presentes na versão atual do repositório.

---

Desenvolvido como projeto prático de aprendizado e portfólio em desenvolvimento de software.
