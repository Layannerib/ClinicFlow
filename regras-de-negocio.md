# Regras de Negócio — ClinicFlow

## 1. Cadastro de Pacientes

**RN01 — Identificação do paciente:** Todo paciente deverá possuir um cadastro com identificador único no sistema.

**RN02 — CPF único:** Não será permitido cadastrar dois pacientes com o mesmo CPF.

**RN03 — Dados obrigatórios:** Para realizar o cadastro, deverão ser informados o nome e o CPF do paciente. O telefone será opcional.

## 2. Cadastro de Atendentes

**RN04 — Identificação do atendente:** Todo atendente cadastrado deverá possuir um identificador único.

**RN05 — Dados do atendente:** O cadastro do atendente deverá conter seu nome e dia de atendimento.

**RN06 — Unicidade do cadastro:** Não será permitido cadastrar dois registros com a mesma combinação de nome e dia de atendimento.

**RN07 — Responsabilidade:** Cada atendimento deverá estar associado a um único atendente responsável.

## 3. Gerenciamento de Filas

**RN08 — Cadastro de filas:** O sistema deverá permitir o cadastro de diferentes filas para organizar os atendimentos da clínica.

**RN09 — Identificação da fila:** Cada fila deverá possuir um nome único.

**RN10 — Classificação por prioridade:** Cada fila deverá possuir um nível de prioridade, podendo ser:
- 1 — Alta;
- 2 — Média;
- 3 — Baixa.

**RN11 — Integridade da prioridade:** Não serão permitidos níveis de prioridade diferentes de 1, 2 ou 3.

## 4. Gerenciamento de Senhas

**RN12 — Geração de senha:** O sistema deverá permitir a geração de uma senha vinculada a uma fila, inicialmente sem paciente associado.

**RN13 — Identificação da senha:** Cada senha deverá possuir um código único, não sendo permitido repetir códigos, mesmo em dias diferentes.

**RN14 — Associação de paciente:** Após a geração da senha, deverá ser possível associar um paciente cadastrado a ela.

**RN15 — Associação única:** Uma senha não poderá receber um segundo paciente após já possuir um paciente associado.

**RN16 — Integridade da associação:** Somente pacientes cadastrados poderão ser associados às senhas.

**RN17 — Cancelamento:** Uma senha cancelada não poderá iniciar um atendimento.

## 5. Gerenciamento dos Atendimentos

**RN18 — Condições para iniciar atendimento:** Somente senhas existentes, com paciente associado e status `aguardando` poderão iniciar um atendimento.

**RN19 — Registro do atendimento:** Todo atendimento deverá possuir uma data e horário de início e estar associado a uma senha e a um atendente.

**RN20 — Impedimento de duplicidade:** Uma mesma senha não poderá gerar mais de um atendimento.

**RN21 — Finalização:** Um atendimento deverá ser finalizado mediante o registro de seu horário de término.

**RN22 — Atualização de status:** Ao finalizar um atendimento, o status da senha correspondente deverá ser atualizado para `finalizada`.

**RN23 — Impedimento de nova utilização:** Senhas finalizadas ou canceladas não poderão iniciar novos atendimentos.

## 6. Controle de Status

**RN24 — Status das senhas:** As senhas poderão apresentar os seguintes status:
- `aguardando`
- `em atendimento`
- `finalizada`
- `cancelada`

**RN25 — Alteração de status:** O status da senha deverá ser atualizado conforme as etapas do atendimento.

**RN26 — Validação dos status:** Não serão permitidos valores diferentes dos status definidos para a senha.

## 7. Integridade dos Dados

**RN27 — Chaves primárias:** Todas as entidades deverão possuir identificadores únicos definidos como chaves primárias.

**RN28 — Chaves estrangeiras:** Os relacionamentos entre pacientes, filas, senhas e atendentes deverão respeitar as chaves estrangeiras definidas no banco de dados.

**RN29 — Exclusão de pacientes:** Caso um paciente associado a uma senha seja excluído, a senha deverá permanecer cadastrada, ficando sem paciente associado.

**RN30 — Proteção dos relacionamentos:** Não será permitida a exclusão de filas, atendentes ou senhas que possuam registros relacionados, conforme as restrições de integridade do banco de dados.

