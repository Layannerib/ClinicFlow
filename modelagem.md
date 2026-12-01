# Modelagem do Banco de Dados — ClinicFlow

## 1. Entidades

O banco de dados do ClinicFlow é composto por cinco entidades principais: PACIENTES, ATENDENTE, FILAS, SENHAS e ATENDIMENTOS.

### 1.1 PACIENTES

Armazena os dados dos pacientes cadastrados no sistema.

| Atributo | Descrição | Tipo |
|---|---|---|
| id_paciente (PK) | Identificador do paciente | INT |
| nome | Nome completo do paciente | VARCHAR(100) |
| cpf | CPF único do paciente | VARCHAR(14) |
| telefone | Telefone para contato | VARCHAR(20) |

### 1.2 ATENDENTE

Armazena os dados dos atendentes da clínica.

| Atributo | Descrição | Tipo |
|---|---|---|
| id_atendente (PK) | Identificador do atendente | INT |
| nome | Nome completo do atendente | VARCHAR(100) |
| dia_atendimento | Dia da semana em que o atendente realiza atendimentos | VARCHAR(20) |

A combinação de nome e dia de atendimento deve ser única.

### 1.3 FILAS

Armazena as filas disponíveis no sistema e seus respectivos níveis de prioridade.

| Atributo | Descrição | Tipo |
|---|---|---|
| id_fila (PK) | Identificador da fila | INT |
| nome | Nome da fila | VARCHAR(100) |
| prioridade | Nível de prioridade da fila | TINYINT UNSIGNED |

Os níveis de prioridade permitidos são:
- 1 — Alta
- 2 — Média
- 3 — Baixa

O nome da fila deve ser único.

### 1.4 SENHAS

Armazena as senhas geradas para organizar a espera dos pacientes.

| Atributo | Descrição | Tipo |
|---|---|---|
| id_senha (PK) | Identificador da senha | INT |
| codigo | Código único da senha | VARCHAR(10) |
| id_paciente (FK) | Identificador do paciente associado à senha, podendo ser nulo | INT |
| id_fila (FK) | Identificador da fila associada à senha | INT |
| data_chegada | Data e horário de chegada | DATETIME |
| status | Situação atual da senha | ENUM |

Os status permitidos são:
- `aguardando`
- `em atendimento`
- `finalizada`
- `cancelada`

A senha é gerada inicialmente sem paciente associado. Posteriormente, o paciente pode ser vinculado a ela.

### 1.5 ATENDIMENTOS

Registra os atendimentos realizados na clínica odontológica.

| Atributo | Descrição | Tipo |
|---|---|---|
| id_atendimento (PK) | Identificador do atendimento | INT |
| id_senha (FK) | Identificador da senha associada ao atendimento | INT |
| id_atendente (FK) | Identificador do atendente responsável | INT |
| inicio | Data e horário de início do atendimento | DATETIME |
| fim | Data e horário de término do atendimento, podendo ser nulo | DATETIME |

Cada senha pode gerar, no máximo, um atendimento.

## 2. Relacionamentos

- **PACIENTES e SENHAS:** um paciente poderá possuir várias senhas, mas cada senha poderá estar associada a, no máximo, um paciente (1:N). A associação é opcional no momento da geração da senha.
- **FILAS e SENHAS:** uma fila poderá possuir várias senhas, mas cada senha estará associada a uma única fila (1:N).
- **SENHAS e ATENDIMENTOS:** uma senha poderá gerar no máximo um atendimento, e cada atendimento estará associado a uma única senha (1:0..1).
- **ATENDENTE e ATENDIMENTOS:** um atendente poderá realizar vários atendimentos, mas cada atendimento será realizado por um único atendente (1:N).

## 3. Restrições de Integridade

- Os identificadores das entidades são definidos como chaves primárias (PK).
- As chaves estrangeiras (FK) estabelecem os relacionamentos entre as tabelas.
- O CPF do paciente deve ser único.
- A combinação de nome e dia de atendimento do atendente deve ser única.
- O nome da fila deve ser único.
- O código da senha deve ser único.
- A prioridade da fila deve aceitar somente os valores 1, 2 ou 3.
- O status da senha deve aceitar somente os valores definidos no ENUM.
- Uma senha pode ser criada sem paciente associado.
- Uma senha pode estar associada a, no máximo, um atendimento.
- A exclusão de um paciente associado a uma senha define o vínculo como nulo.
- A exclusão de uma fila vinculada a uma senha é restrita.
- A exclusão de um atendente vinculado a um atendimento é restrita.
- A exclusão de uma senha vinculada a um atendimento é restrita.
- As atualizações das chaves referenciadas são propagadas conforme as regras ON UPDATE CASCADE.

## 4. Regras de Negócio

- Uma senha deve ser gerada antes da associação do paciente.
- Somente senhas com paciente associado e status `aguardando` podem iniciar um atendimento.
- Senhas finalizadas ou canceladas não podem iniciar um atendimento.
- Ao finalizar um atendimento, a senha correspondente deve passar para o status `finalizada`.
- Cada senha pode gerar apenas um atendimento.

## 5. Fluxo do Sistema

1. Uma senha é gerada e vinculada a uma fila, inicialmente sem paciente associado.
2. O paciente é cadastrado ou identificado no sistema.
3. O paciente é associado à senha gerada.
4. O atendimento é iniciado por um atendente.
5. O atendimento é finalizado, registrando seu horário de término e atualizando o status da senha.