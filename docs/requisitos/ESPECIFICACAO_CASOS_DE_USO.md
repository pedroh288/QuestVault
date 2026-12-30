# Especificação dos casos de uso

| Campo | Informação |
|---|---|
| Identificador | DOC-004 |
| Data | 2026-12-29 |
| Versão do documento | 1.1.0 |
| Responsável | @pedroh288 |
| Estado | Proposto; aguarda revisão humana |
| Fontes | [Requisitos](REQUISITOS.md), [Regras de negócio](REGRAS_DE_NEGOCIO.md) |

O ator de todos os casos é o **Usuário**. O diagrama está em [Casos de uso](../arquitetura/diagramas/CASOS_DE_USO.md). Todos estão implementados no terminal, com os limites indicados na [matriz de rastreabilidade](RASTREABILIDADE.md#2-situação-da-implementação).

## UC-01 — Organizar matérias e conteúdos

- **Objetivo:** manter a estrutura em que as questões são classificadas.
- **Pré-condição:** nenhuma.
- **Fluxo principal:**
  1. O usuário escolhe matérias ou conteúdos.
  2. O sistema lista os registros existentes.
  3. O usuário informa o nome e, para um conteúdo, a matéria.
  4. O sistema valida e grava o registro.
- **Alternativas:** 4a. Nome vazio ou repetido: o sistema informa o problema e nada é gravado.
- **Pós-condição:** matéria ou conteúdo disponível para uso.
- **Pendência:** edição e exclusão de matérias e conteúdos (DP-04).
- **Referências:** RF-001, RF-002; RN-001, RN-002.

## UC-02 — Cadastrar questão

- **Objetivo:** incluir uma questão completa no acervo.
- **Pré-condição:** existir ao menos um conteúdo.
- **Fluxo principal:**
  1. O usuário solicita o cadastro.
  2. O sistema apresenta matérias e conteúdos.
  3. O usuário informa conteúdo, enunciado, tipo, dificuldade, alternativas e gabarito e, se houver, resolução e origem.
  4. O usuário confirma o envio.
  5. O sistema valida os dados e grava questão e alternativas juntas.
  6. O sistema confirma o cadastro.
- **Alternativas:**
  - 2a. Não há conteúdo: o sistema orienta a realizar o UC-01.
  - 4a. O usuário cancela: nada é gravado.
  - 5a. Dados inválidos: o sistema mostra os problemas e volta ao passo 3.
  - 5b. Falha na gravação: tudo é desfeito e o sistema informa.
- **Pós-condição:** questão disponível para resolução.
- **Referências:** RF-003, RF-004; RN-003 a RN-009; SEQ-01, ATV-01, EST-01.

## UC-03 — Gerenciar questões

- **Objetivo:** consultar, editar ou excluir questões.
- **Pré-condição:** existir questão cadastrada.
- **Fluxo principal:**
  1. O usuário filtra por matéria, conteúdo ou dificuldade.
  2. O sistema lista as questões encontradas.
  3. O usuário abre uma questão.
  4. O usuário edita ou solicita a exclusão.
  5. O sistema valida, pede confirmação quando for exclusão e aplica a mudança.
- **Alternativas:**
  - 2a. Nenhuma questão encontrada: o sistema informa.
  - 5a. Exclusão de questão em uso: o sistema recusa e explica o motivo (RN-015).
  - 5b. Edição de questão em uso: o sistema recusa, até a decisão da DP-08.
- **Pós-condição:** acervo atualizado ou inalterado.
- **Referências:** RF-005, RF-006; RN-015; EST-01.

## UC-04 — Resolver questão

- **Objetivo:** responder a uma questão avulsa e ver a correção.
- **Pré-condição:** existir questão com gabarito.
- **Fluxo principal:**
  1. O usuário escolhe uma questão.
  2. O sistema apresenta enunciado e alternativas, sem gabarito.
  3. O usuário responde.
  4. O sistema compara a resposta com o gabarito.
  5. O sistema registra a tentativa (inclui UC-05).
  6. O sistema mostra resultado, gabarito e resolução, se houver.
- **Alternativas:**
  - 1a. Questão inexistente: o sistema informa e encerra.
  - 3a. O usuário desiste: nenhuma tentativa é registrada.
  - 5a. Falha no registro: o sistema informa que a resposta não foi salva.
- **Extensão:** 6a. Resposta incorreta e usuário deseja classificar: UC-06.
- **Pós-condição:** nova tentativa no histórico.
- **Referências:** RF-007, RF-008; RN-007, RN-020; SEQ-02, ATV-02.

## UC-05 — Registrar tentativa

- **Objetivo:** guardar uma resposta. É incluído por UC-04, UC-09 e UC-11, e nunca é iniciado diretamente pelo usuário.
- **Pré-condição:** resposta já corrigida.
- **Fluxo principal:**
  1. O sistema reúne questão, resposta e resultado e, em quiz ou simulado, a posição respondida.
  2. O sistema grava uma nova tentativa com data e horário.
- **Alternativas:** 2a. Falha na gravação: o caso que o incluiu é avisado.
- **Pós-condição:** tentativa gravada, sem alterar as anteriores.
- **Referências:** RF-009; RN-010, RN-011; SEQ-03, ATV-02.

## UC-06 — Classificar erro

- **Objetivo:** registrar por que a questão foi errada. Estende UC-04, UC-07, UC-09 e UC-11.
- **Pré-condição:** existir tentativa incorreta.
- **Fluxo principal:**
  1. O sistema apresenta os sete tipos de erro.
  2. O usuário escolhe um ou mais e pode acrescentar uma observação.
  3. O sistema valida e associa os tipos à tentativa.
- **Alternativas:**
  - 1a. A tentativa está correta: o sistema informa que não há erro a classificar.
  - 2a. O usuário prefere não classificar: a tentativa fica sem classificação.
  - 3a. Tipo inválido: o sistema pede nova escolha.
- **Pós-condição:** tentativa com os tipos de erro registrados.
- **Referências:** RF-010; RN-012 a RN-014; SEQ-03, ATV-03.

## UC-07 — Consultar histórico

- **Objetivo:** rever as tentativas anteriores.
- **Pré-condição:** nenhuma.
- **Fluxo principal:**
  1. O usuário pede o histórico geral ou de uma questão.
  2. O sistema lista as tentativas, da mais recente para a mais antiga.
  3. O usuário pode abrir uma tentativa para ver os detalhes.
- **Alternativas:** 2a. Não há tentativas: o sistema informa.
- **Extensão:** 3a. Tentativa incorreta e usuário deseja classificar: UC-06.
- **Pós-condição:** nenhuma mudança, salvo a extensão.
- **Referências:** RF-011; RN-010; SEQ-04.

## UC-08 — Criar quiz

- **Objetivo:** montar uma prática rápida, com correção imediata.
- **Pré-condição:** existir questão com gabarito.
- **Fluxo principal:**
  1. O usuário informa filtros e quantidade.
  2. O sistema seleciona questões compatíveis, sem repetição.
  3. O sistema cria o quiz com as questões em ordem.
- **Alternativas:**
  - 2a. Nenhuma questão encontrada: o sistema sugere rever os filtros e nada é gravado.
  - 2b. Menos questões que o pedido: o sistema avisa e usa as disponíveis.
- **Pós-condição:** quiz criado; segue para o UC-09.
- **Referências:** RF-012, RF-013; RN-016; ATV-04, EST-02.

## UC-09 — Realizar quiz

- **Objetivo:** praticar e aprender com a correção de cada questão.
- **Pré-condição:** quiz não finalizado.
- **Fluxo principal:**
  1. O sistema apresenta a próxima questão.
  2. O usuário responde.
  3. O sistema corrige, registra a tentativa (inclui UC-05) e mostra o resultado e a resolução.
  4. Os passos 1 a 3 se repetem até a última questão.
  5. O sistema finaliza o quiz e mostra o resumo.
- **Alternativas:** 2a. O usuário interrompe: o quiz fica aberto para retomada.
- **Extensão:** 3a. Resposta incorreta e usuário deseja classificar: UC-06.
- **Pós-condição:** tentativas registradas e quiz finalizado ou em andamento.
- **Referências:** RF-008, RF-013, RF-016; RN-007, RN-017, RN-018; ATV-04, EST-02.

## UC-10 — Criar simulado

- **Objetivo:** montar uma avaliação com nome e questões definidas.
- **Pré-condição:** existir questão com gabarito.
- **Fluxo principal:**
  1. O usuário informa nome, filtros e quantidade.
  2. O sistema propõe questões compatíveis, sem repetição.
  3. O usuário confirma a seleção.
  4. O sistema grava o simulado e as questões em ordem.
- **Alternativas:**
  - 2a. Nenhuma questão encontrada: o sistema sugere rever os filtros.
  - 2b. Menos questões que o pedido: o sistema avisa a quantidade disponível.
  - 3a. O usuário cancela: nada é gravado.
- **Pós-condição:** simulado criado e ainda não iniciado.
- **Referências:** RF-012, RF-014; RN-016; SEQ-05, EST-02.

## UC-11 — Realizar simulado

- **Objetivo:** avaliar o desempenho em condição próxima à de uma prova.
- **Pré-condição:** simulado criado.
- **Fluxo principal:**
  1. O usuário escolhe um simulado aberto.
  2. O sistema apresenta a próxima questão, sem gabarito.
  3. O usuário responde.
  4. O sistema corrige e registra a tentativa (inclui UC-05), sem mostrar o resultado.
  5. Os passos 2 a 4 se repetem.
  6. O usuário confirma a finalização.
  7. O sistema registra a finalização e mostra resultado, gabaritos e resoluções.
- **Alternativas:**
  - 1a. Simulado já finalizado: o sistema mostra só o resultado.
  - 3a. O usuário interrompe: o simulado fica aberto para retomada.
  - 6a. Restam questões sem resposta: são registradas em branco (RN-011).
- **Extensão:** 7a. Há erros e o usuário deseja classificar: UC-06.
- **Pós-condição:** simulado finalizado ou em andamento.
- **Referências:** RF-008, RF-015, RF-016; RN-007, RN-011, RN-017 a RN-019; SEQ-06, ATV-05, EST-02.

## UC-12 — Consultar desempenho

- **Objetivo:** acompanhar os resultados.
- **Pré-condição:** nenhuma.
- **Fluxo principal:**
  1. O usuário pede o desempenho geral ou o resultado de um quiz ou simulado finalizado.
  2. O sistema mostra total, acertos, erros e aproveitamento.
- **Alternativas:** 2a. Não há tentativas: o sistema mostra valores zerados e informa.
- **Pós-condição:** nenhuma mudança.
- **Limite:** recortes por matéria, conteúdo, dificuldade ou tipo de erro são futuros (RF-F04).
- **Referências:** RF-016, RF-017; RN-019.

## Relações entre casos de uso

| Relação | Justificativa |
|---|---|
| UC-04, UC-09 e UC-11 incluem UC-05 | Toda resposta corrigida é sempre registrada, do mesmo modo. |
| UC-06 estende UC-04, UC-07, UC-09 e UC-11 | A classificação é opcional e só ocorre quando há erro. |

A seleção de questões é um passo comum de UC-08 e UC-10. Não virou caso de uso próprio porque não entrega resultado isolado ao usuário.

## Histórico de alterações

| Versão | Data | Alteração |
|---|---|---|
| 1.0.0 | 2026-12-29 | Criação do documento. |
| 1.1.0 | 2026-12-29 | Situação dos casos e edição de questões em uso. |
