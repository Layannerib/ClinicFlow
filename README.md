# ClinicFlow

## Sistema de Gerenciamento de Filas e Atendimento Odontológico

### 1. Sobre o projeto

O ClinicFlow é um sistema desenvolvido para organizar e gerenciar o fluxo de pacientes de uma clínica odontológica, desde o registro de sua chegada até a finalização do atendimento.

O sistema busca facilitar o gerenciamento das filas de espera, a geração de senhas, a associação de pacientes e o registro dos atendimentos realizados.

### 2. Objetivo

Desenvolver um sistema de gerenciamento de filas e atendimentos odontológicos, utilizando um banco de dados relacional e uma API em Python, com o propósito de organizar os processos da clínica e facilitar o controle dos atendimentos.

### 3. Funcionalidades

- Cadastro e consulta de pacientes.
- Cadastro e consulta de atendentes.
- Cadastro e consulta de filas.
- Geração de senhas para atendimento.
- Associação de pacientes às senhas.
- Gerenciamento de prioridades das filas.
- Registro do início dos atendimentos.
- Finalização dos atendimentos.
- Consulta ao histórico de atendimentos.

### 4. Tecnologias utilizadas

**Banco de dados:**
- MySQL 8 – Sistema de gerenciamento de banco de dados.
- MySQL Workbench – Modelagem e administração do banco.

**Backend:**
- Python – Linguagem de programação.
- FastAPI – Framework para desenvolvimento da API.
- SQLAlchemy – Mapeamento objeto-relacional (ORM).
- Pydantic – Validação e estruturação dos dados.

**Versionamento:**
- Git – Controle de versão.
- GitHub – Hospedagem do repositório e gerenciamento do projeto.

### 5. Recursos do banco de dados

O projeto utiliza recursos avançados do MySQL, incluindo:

- Restrições de integridade.
- Consultas avançadas e otimizadas.
- Views (visões).
- Transações.
- Triggers (gatilhos).
- Stored Procedures (procedimentos armazenados).
- Functions (funções).

### 6. Como executar o projeto

**Pré-requisitos:**

- Python instalado.
- MySQL 8 instalado e em execução.
- Git instalado.

**1. Clonar o repositório**

```bash
git clone https://github.com/Layannerib/ClinicFlow.git
```

**2. Configurar o banco de dados**

- Abra o MySQL Workbench.
- Crie o banco de dados `clinic_flow`.
- Execute os arquivos SQL do projeto na seguinte ordem:
  1. `schema.sql` – Criação das tabelas e restrições.
  2. `inserts.sql` – Inserção dos dados iniciais.
  3. `recursos_avancados.sql` – Criação das procedures, functions, triggers e views.

**3. Configurar o backend**

Acesse a pasta do backend:

```bash
cd ClinicFlow/backend
```

Crie um ambiente virtual:

```bash
python -m venv .venv
```

Ative o ambiente virtual no Windows:

```bash
.venv\Scripts\activate
```

Instale as dependências necessárias:

```bash
pip install fastapi uvicorn sqlalchemy pymysql python-dotenv pydantic
```

**4. Configurar as variáveis de ambiente**

Crie um arquivo `.env` dentro da pasta `backend`, contendo as informações de conexão com o banco de dados:

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=seu_usuario
DB_PASSWORD=sua_senha
DB_NAME=clinic_flow
```

Substitua os valores de usuário e senha pelas credenciais configuradas no MySQL.

**Importante:** o arquivo `.env` contém informações sensíveis e não deve ser enviado ao GitHub.

**5. Executar a API**

Com o ambiente virtual ativado e o banco de dados em execução, execute:

```bash
uvicorn app.main:app --reload
```

A API estará disponível em:

```text
http://127.0.0.1:8000
```

A documentação interativa das rotas poderá ser acessada pelo Swagger:

```text
http://127.0.0.1:8000/docs
```

### 7. Documentação

Os documentos relacionados aos requisitos, regras de negócio e modelagem do sistema estão disponíveis na pasta `docs/` do repositório.

### 8. Equipe

- Layanne Vitória Ribeiro Carvalho
- Sabrine Yasmin Silva Melo
- Valterson Divino de Araújo Júnior
- Khauan Vinicius Lemos Baima
- Luis Eduardo Soares Leão da Silva

### 9. Status do projeto

Em desenvolvimento.