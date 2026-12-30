# Diagrama de classes

| Campo | Informação |
|---|---|
| Identificador | DIAG-002 |
| Data | 2026-12-29 |
| Versão do documento | 1.1.0 |
| Versão representada | Em desenvolvimento; nenhuma versão lançada |
| Estado | Proposto; aguarda revisão humana |
| Fontes | [Modelo de dados](../MODELO_DE_DADOS.md), [Regras de negócio](../../requisitos/REGRAS_DE_NEGOCIO.md) |

## CLS-01 — Modelo conceitual do domínio

Mostra entidades, atributos e multiplicidades. Não há métodos, porque nenhum foi definido. As classes são conceitos do domínio e não obrigam a criar classes em Python.

![CLS-01 — Modelo conceitual do domínio](CLS-01-dominio.svg)

Fonte: [CLS-01-dominio.puml](CLS-01-dominio.puml)

A ligação entre SimuladoQuestao e Tentativa foi definida no [ADR-004](../../decisoes/ADR-004-vinculo-entre-tentativa-e-simulado.md). Responsabilidades e correspondência com o banco estão no [Modelo de dados](../MODELO_DE_DADOS.md).

## Histórico de alterações

| Versão | Data | Alteração |
|---|---|---|
| 1.0.0 | 2026-12-29 | Criação do documento. |
| 1.1.0 | 2026-12-29 | ADR-004 aprovado. |
