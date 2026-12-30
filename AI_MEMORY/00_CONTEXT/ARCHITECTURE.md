---
tipo: arquitetura
status: proposed
atualizado_em: "2026-12-29"
---
# Arquitetura

> Visão estrutural resumida. Decisões individuais permanecem nos ADRs oficiais.

## Organização
Camadas propostas (DP-12), com dependência em uma só direção: Interface → Serviços → Persistência → SQLite.

## Componentes e responsabilidades
| Componente | Responsabilidade | Dependências | Situação |
|---|---|---|---|
| Interface | Conversar com o usuário no terminal | Serviços | Não existe |
| Serviços | Casos de uso e regras de negócio | Persistência | Não existe |
| Persistência | Leitura e gravação | SQLite | Parcial, em `database/` |
| SQLite | Dados e integridade | — | Esquema em `database/schema.sql` |

## Entidades
Materia, Conteudo, Questao, Alternativa, Tentativa, Simulado e SimuladoQuestao. Os tipos de erro são atributo da tentativa, guardados na tabela `tentativa_erros`. Detalhes: [MODELO_DE_DADOS.md](../../docs/arquitetura/MODELO_DE_DADOS.md).

## Diagramas
- [Índice dos diagramas](../../docs/arquitetura/diagramas/README.md)

## Decisões relacionadas
- [Índice de decisões](../02_MEMORY/DECISIONS/README.md)

## Limitações e pontos de evolução
Ver [ARQUITETURA_PLANEJADA.md](../../docs/arquitetura/ARQUITETURA_PLANEJADA.md#3-pontos-de-atenção).
