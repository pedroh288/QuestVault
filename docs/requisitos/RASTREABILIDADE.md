# Matriz de rastreabilidade

| Campo | Informação |
|---|---|
| Identificador | DOC-007 |
| Data | 2026-12-29 |
| Versão do documento | 1.0.0 |
| Responsável | @pedroh288 |
| Estado | Proposto; aguarda revisão humana |

## 1. Requisitos, casos de uso e diagramas

| Requisito | Objetivo | Caso de uso | Regras | Entidades | Diagramas |
|---|---|---|---|---|---|
| RF-001 | OBJ-01 | UC-01 | RN-001 | Materia | CDU-01, CLS-01 |
| RF-002 | OBJ-01 | UC-01 | RN-002 | Conteudo | CDU-01, CLS-01 |
| RF-003 | OBJ-01 | UC-02 | RN-003 a RN-006, RN-009 | Questao | SEQ-01, ATV-01, EST-01 |
| RF-004 | OBJ-01 | UC-02 | RN-007, RN-008 | Alternativa | SEQ-01, ATV-01 |
| RF-005 | OBJ-01 | UC-03 | RN-003, RN-005 | Questao | CDU-01 |
| RF-006 | OBJ-01 | UC-03 | RN-015 | Questao | EST-01 |
| RF-007 | OBJ-02 | UC-04 | RN-020 | Questao, Alternativa | SEQ-02, ATV-02 |
| RF-008 | OBJ-02 | UC-04, UC-09, UC-11 | RN-007 | Alternativa | SEQ-02, ATV-02 |
| RF-009 | OBJ-03 | UC-05 | RN-010, RN-011 | Tentativa | SEQ-03, ATV-02 |
| RF-010 | OBJ-04 | UC-06 | RN-012 a RN-014 | Tentativa | SEQ-03, ATV-03 |
| RF-011 | OBJ-03, OBJ-05 | UC-07 | RN-010 | Tentativa | SEQ-04 |
| RF-012 | OBJ-02 | UC-08, UC-10 | RN-016 | Questao, SimuladoQuestao | SEQ-05, ATV-04 |
| RF-013 | OBJ-02 | UC-08, UC-09 | RN-016, RN-017 | Simulado, SimuladoQuestao | ATV-04, EST-02 |
| RF-014 | OBJ-02 | UC-10 | RN-016 | Simulado, SimuladoQuestao | SEQ-05, EST-02 |
| RF-015 | OBJ-02 | UC-11 | RN-017, RN-018 | Simulado, Tentativa | SEQ-06, ATV-05, EST-02 |
| RF-016 | OBJ-05 | UC-09, UC-11, UC-12 | RN-018, RN-019 | Simulado, Tentativa | SEQ-06, ATV-04, ATV-05 |
| RF-017 | OBJ-05 | UC-12 | RN-019 | Tentativa | CDU-01 |

## 2. Requisitos e código existente

Serve para orientar a próxima fase. A existência de uma função de persistência não torna o requisito disponível: falta a aplicação que a utilize.

| Requisito | O que já existe | O que falta na persistência |
|---|---|---|
| RF-001, RF-002 | `materias.py`, `conteudos.py`: cadastro e consulta | Nada para o cadastro e a consulta |
| RF-003, RF-004 | `questoes.py`, `alternativas.py` | Cinco níveis (DP-01), gravação conjunta (RN-009), validação do gabarito (RN-007) |
| RF-005 | Consulta geral, por conteúdo e por identificador | Filtros por matéria e dificuldade |
| RF-006 | Exclusão | Edição; mensagem clara para a exclusão recusada |
| RF-009 | `tentativas.py`: registro | Vínculo com simulado (ADR-004) |
| RF-010 | `tentativa_erros.py`: registro e consulta | Recusa de tentativas corretas (RN-012) |
| RF-011 | Consulta geral e por questão | Tipos de erro na mesma consulta |
| RF-012 a RF-016 | Somente tabelas `simulados` e `simulado_questoes` | Todas as operações |
| RF-017 | Cálculo do desempenho geral | Nada para o desempenho básico |

RF-007 e RF-008 dependem de serviços e de interface, que não existem.

## 3. Testes

Não há testes automatizados relacionados aos requisitos. Os scripts em `test/` são demonstrações manuais, não versionadas. A coluna de testes deverá ser incluída nesta matriz quando eles existirem.

## 4. Histórico de alterações

| Versão | Data | Alteração |
|---|---|---|
| 1.0.0 | 2026-12-29 | Criação do documento. |
