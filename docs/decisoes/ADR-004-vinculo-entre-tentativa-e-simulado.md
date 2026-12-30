# ADR-004 — Vínculo entre tentativa e simulado

> **ADR:** Architecture Decision Record (Registro de Decisão Arquitetural)

| Campo | Informação |
|---|---|
| Identificador | ADR-004 |
| Data | 2026-12-29 |
| Responsável | @pedroh288 |
| Estado | Aprovado |
| Categoria | Banco de Dados |
| Decisões relacionadas | [ADR-003](ADR-003-diferenca-entre-quiz-e-simulado.md), DP-03 |

## 1. Contexto

O projeto prevê o histórico de resultados de quizzes e simulados. No esquema existente, `tentativas` se liga à questão, mas não ao simulado em que a resposta foi dada.

## 2. Problema a ser Resolvido

Como saber quais tentativas pertencem a um quiz ou simulado, já que a mesma questão pode ser respondida várias vezes em situações diferentes?

## 3. Alternativas Consideradas

### Alternativa A — Tentativa aponta para a questão do simulado

- **Descrição:** ligação opcional de `Tentativa` para `SimuladoQuestao`.
- **Vantagens:** identifica o simulado e a posição; tentativas avulsas ficam sem ligação.
- **Desvantagens:** é preciso garantir que as duas pontas indiquem a mesma questão.

### Alternativa B — Tentativa aponta para o simulado

- **Descrição:** ligação opcional de `Tentativa` para `Simulado`.
- **Vantagens:** consulta mais direta do resultado.
- **Desvantagens:** não impede registrar uma questão que não faz parte do simulado.

### Alternativa C — Deduzir pelas datas

- **Descrição:** considerar as tentativas feitas entre a criação e a finalização.
- **Vantagens:** não muda o banco.
- **Desvantagens:** não é confiável, pois a mesma questão pode ser respondida fora do simulado no período.

## 4. Decisão Tomada

**Alternativa selecionada:** A, aprovada pelo responsável em 2026-12-29.

Cada questão de um simulado teria no máximo uma tentativa. Refazer o simulado criaria outro (RN-018).

## 5. Justificativa Técnica

- **Requisitos atendidos:** RF-015 e RF-016.
- **Benefícios esperados:** resultado correto por simulado e retomada de onde parou.
- **Compatibilidade:** tentativas existentes continuariam válidas, como avulsas.

## 6. Consequências

- **Positivas:** o estado do simulado pode ser calculado, sem campo novo.
- **Negativas:** exige alterar uma tabela existente.
- **Riscos identificados:** a exclusão de simulados precisará preservar ou tratar as tentativas ligadas (DP-04).

## 7. Plano de Implementação

Implementado na versão 1 de `database/schema.sql`, com uma chave dupla que garante a mesma questão nas duas pontas.

## 8. Referências

- `database/schema.sql`
- [Modelo de dados](../arquitetura/MODELO_DE_DADOS.md)

---

**Fim do ADR — ADR-004**
