# ADR-002 — Tecnologias iniciais

> **ADR:** Architecture Decision Record (Registro de Decisão Arquitetural)

| Campo | Informação |
|---|---|
| Identificador | ADR-002 |
| Data | 2026-12-29 |
| Responsável | @pedroh288 |
| Estado | Aprovado |
| Categoria | Tecnologia |
| Decisões relacionadas | [ADR-003](ADR-003-diferenca-entre-quiz-e-simulado.md), [ADR-004](ADR-004-vinculo-entre-tentativa-e-simulado.md) |

## 1. Contexto

O QuestVault é pessoal e local. O responsável definiu as tecnologias iniciais, e a camada de persistência existente já usa Python e SQLite.

## 2. Problema a ser Resolvido

Com quais tecnologias a primeira versão será desenvolvida?

## 3. Alternativas Consideradas

A decisão foi informada pronta pelo responsável. O repositório não registra a avaliação de outras alternativas, e nenhuma foi acrescentada aqui.

## 4. Decisão Tomada

**Alternativa selecionada:** Python, SQLite e interface de terminal.

Interface gráfica ou web é possibilidade futura e não obrigatória na primeira versão.

## 5. Justificativa Técnica

Análise feita ao documentar, posterior à decisão:

- **Requisitos atendidos:** RNF-001, RNF-002 e RNF-003.
- **Benefícios esperados:** funcionamento local, sem servidor de banco de dados.
- **Compatibilidade:** o código existente usa só a biblioteca padrão do Python.
- **Considerações de segurança:** os dados ficam no computador do usuário e fora do Git.

## 6. Consequências

- **Positivas:** instalação simples e continuidade com o código existente.
- **Negativas:** o terminal limita a apresentação de imagens e fórmulas.
- **Limitações aceitas:** uso por uma pessoa, em um computador.
- **Riscos identificados:** mudanças no esquema precisam de migração para preservar os dados.

## 7. Plano de Implementação

Não faz parte da fase de documentação. Antes de iniciar, resolver as [decisões pendentes](../requisitos/DECISOES_PENDENTES.md).

## 8. Referências

- [Requisitos](../requisitos/REQUISITOS.md)
- [Arquitetura planejada](../arquitetura/ARQUITETURA_PLANEJADA.md)

---

**Fim do ADR — ADR-002**
