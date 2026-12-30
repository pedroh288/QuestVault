# ADR-003 — Diferença entre quiz e simulado

> **ADR:** Architecture Decision Record (Registro de Decisão Arquitetural)

| Campo | Informação |
|---|---|
| Identificador | ADR-003 |
| Data | 2026-12-29 |
| Responsável | @pedroh288 |
| Estado | Aprovado |
| Categoria | Arquitetura |
| Decisões relacionadas | [ADR-004](ADR-004-vinculo-entre-tentativa-e-simulado.md), DP-02 |

## 1. Contexto

O projeto prevê quizzes e simulados. O esquema existente tem uma só tabela, `simulados`, com os modos `treino` e `simulado`, mas nenhum documento explica a diferença.

## 2. Problema a ser Resolvido

O que diferencia um quiz de um simulado, e os dois precisam de entidades separadas?

## 3. Alternativas Consideradas

### Alternativa A — Uma entidade com dois modos

- **Descrição:** `Simulado` guarda os dois; o modo define quando a correção aparece.
- **Vantagens:** aproveita o esquema existente e evita estruturas repetidas.
- **Desvantagens:** o nome da entidade não deixa claro que inclui quizzes.

### Alternativa B — Entidades separadas

- **Descrição:** criar `Quiz` e `QuizQuestao`.
- **Vantagens:** nomes diretos e evolução independente.
- **Desvantagens:** duplica estrutura, consultas e histórico sem diferença de dados que justifique.

### Alternativa C — Quiz sem registro próprio

- **Descrição:** o quiz seria só uma sequência de questões avulsas.
- **Vantagens:** mais simples.
- **Desvantagens:** não guarda o resultado do quiz nem permite retomá-lo.

## 4. Decisão Tomada

**Alternativa selecionada:** A, aprovada pelo responsável em 2026-12-29.

| Aspecto | Quiz (modo `treino`) | Simulado (modo `simulado`) |
|---|---|---|
| Objetivo | Praticar e aprender com cada questão | Avaliar o desempenho do conjunto |
| Criação | Filtros e quantidade, com início imediato | Nome, filtros, quantidade e confirmação |
| Correção | Após cada resposta | Só após a finalização |
| Classificação do erro | Logo após a questão ou depois | Após a finalização |
| Finalização | Automática, na última resposta | Confirmada pelo usuário |

## 5. Justificativa Técnica

- **Requisitos atendidos:** RF-013 a RF-016.
- **Compatibilidade:** usa os modos já existentes. Como `nome` é obrigatório no esquema, o quiz precisará de um nome gerado pelo sistema.
- **Impacto na arquitetura:** um só serviço atende aos dois modos.

## 6. Consequências

- **Positivas:** histórico e desempenho tratados de um só modo.
- **Negativas:** o fluxo precisa respeitar o modo em cada etapa.
- **Riscos identificados:** se os dois passarem a guardar dados muito diferentes, a separação deverá ser reavaliada.

## 7. Plano de Implementação

Implementado em `services/simulados.py`. O quiz recebe o nome "Quiz" e se distingue pela data.

## 8. Referências

- `database/schema.sql`
- [Especificação dos casos de uso](../requisitos/ESPECIFICACAO_CASOS_DE_USO.md), UC-08 a UC-11

---

**Fim do ADR — ADR-003**
