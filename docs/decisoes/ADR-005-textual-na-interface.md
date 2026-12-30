# ADR-005 — Textual na interface de terminal

> **ADR:** Architecture Decision Record (Registro de Decisão Arquitetural)

| Campo | Informação |
|---|---|
| Identificador | ADR-005 |
| Data | 2026-12-30 |
| Responsável | @pedroh288 |
| Estado | Aprovado |
| Categoria | Tecnologia |
| Decisões relacionadas | [ADR-002](ADR-002-tecnologias-iniciais.md) |

## 1. Contexto

A primeira interface usava `input` e `print`, só com a biblioteca padrão. O responsável pediu uma interface de terminal melhor.

## 2. Problema a ser Resolvido

Como melhorar a interface sem sair do terminal?

## 3. Alternativas Consideradas

| Alternativa | Vantagens | Desvantagens |
|---|---|---|
| Biblioteca padrão | Nada a instalar | Sem rolagem própria, campo fixo, mouse nem adaptação ao tamanho da janela |
| Textual | Oferece esses recursos e testes em terminal simulado | Primeira dependência externa |

## 4. Decisão Tomada

**Alternativa selecionada:** Textual, restrito à pasta `interface/`.

O ADR-002 continua válido: Python, SQLite e terminal. Muda só o uso exclusivo da biblioteca padrão.

## 5. Consequências

- **Positivas:** opções por número, setas ou mouse, e histórico da conversa sempre visível.
- **Negativas:** a instalação passa a exigir um ambiente virtual.
- **Limitações aceitas:** os testes da interface ficam mais lentos.

## 6. Referências

- [Arquitetura](../ARQUITETURA.md)

---

**Fim do ADR — ADR-005**
