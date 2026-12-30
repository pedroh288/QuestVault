# Matriz de rastreabilidade

| Campo | Informação |
|---|---|
| Identificador | DOC-007 |
| Data | 2026-12-29 |
| Versão do documento | 1.2.0 |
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
| RF-018 | OBJ-05 | — | — | — | — |

## 2. Situação da implementação

Todos os requisitos abaixo estão disponíveis no terminal. Os testes ficam em `tests/`.

| Requisito | Código | Testes | Limites |
|---|---|---|---|
| RF-001, RF-002 | `database/materias.py`, `database/conteudos.py` | `test_banco.py`, `test_interface.py` | Sem edição nem exclusão (DP-04) |
| RF-003, RF-004 | `services/questoes.py` | `test_questoes.py`, `test_interface.py` | |
| RF-005 | `database/questoes.py` | `test_questoes.py` | |
| RF-006 | `services/questoes.py` | `test_questoes.py` | Só questões sem uso (DP-04, DP-08); edita enunciado, dificuldade e resolução |
| RF-007 a RF-009 | `services/resolucao.py` | `test_estudo.py`, `test_interface.py` | |
| RF-010 | `services/resolucao.py` | `test_estudo.py`, `test_interface.py` | Não remove um tipo já registrado |
| RF-011 | `database/tentativas.py` | `test_estudo.py` | |
| RF-012 a RF-016 | `services/simulados.py` | `test_estudo.py`, `test_interface.py` | Sem limite de tempo nem cancelamento (DP-07) |
| RF-017 | `database/tentativas.py` | `test_estudo.py`, `test_interface.py` | |
| RF-018 | `interface/comandos.py` | `test_interface.py` | |

Os requisitos futuros (RF-F01 a RF-F07) não foram iniciados.

## 3. Regras de negócio e testes

| Regras | Testes |
|---|---|
| RN-001, RN-002 | `test_banco.py` |
| RN-003 a RN-009, RN-015 | `test_questoes.py` |
| RN-010 a RN-014, RN-016 a RN-019 | `test_estudo.py` |
| RN-020 | Sem teste específico; o gabarito só é exibido após a resposta |

## 4. Histórico de alterações

| Versão | Data | Alteração |
|---|---|---|
| 1.0.0 | 2026-12-29 | Criação do documento. |
| 1.1.0 | 2026-12-29 | Situação da implementação e testes. |
| 1.2.0 | 2026-12-30 | RF-018, comandos com barra. |
