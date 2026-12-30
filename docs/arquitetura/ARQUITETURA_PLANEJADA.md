# Arquitetura planejada

| Campo | Informação |
|---|---|
| Identificador | DOC-009 |
| Data | 2026-12-29 |
| Versão do documento | 1.1.0 |
| Responsável | @pedroh288 |
| Estado | Proposto; aguarda decisão (DP-12) |
| Fontes | [Requisitos](../requisitos/REQUISITOS.md), [ADR-002](../decisoes/ADR-002-tecnologias-iniciais.md) |

Tecnologias e interface inicial estão confirmadas no ADR-002. **A divisão em camadas foi implementada como proposta e ainda aguarda confirmação (DP-12).**

## 1. Camadas

| Camada | Responsabilidade | Não deve | Situação |
|---|---|---|---|
| Interface | Receber comandos e mostrar resultados no terminal. | Conter regras de negócio ou SQL. | `interface/` |
| Serviços | Conduzir os casos de uso e aplicar as regras de negócio. | Depender do terminal. | `services/` |
| Persistência | Ler e gravar dados, com transações. | Decidir regras de fluxo. | `database/` |
| SQLite | Guardar os dados e garantir a integridade. | — | Esquema em `database/schema.sql` |

As dependências seguem uma só direção: Interface → Serviços → Persistência → SQLite. Assim, uma interface gráfica ou web futura poderia usar os mesmos serviços (RNF-008).

## 2. Serviços conceituais

São os participantes dos [diagramas de sequência](diagramas/SEQUENCIA.md). Os nomes descrevem responsabilidades e não fixam nomes de módulos ou classes. No código, estão em `services/questoes.py`, `services/resolucao.py` e `services/simulados.py`; histórico e desempenho são consultas de `database/tentativas.py`.

| Serviço | Casos de uso |
|---|---|
| Questões | UC-01, UC-02, UC-03 |
| Resolução | UC-04, UC-05, UC-06 |
| Histórico | UC-07, UC-12 |
| Simulados | UC-08, UC-09, UC-10, UC-11 |

## 3. Pontos de atenção

- **Transações:** `usar_conexao`, em `database/connection.py`, permite que várias operações usem a mesma transação.
- **Migração:** a versão do banco fica em `PRAGMA user_version`. Toda mudança em `schema.sql` exige nova versão e um passo de migração.
- **Consultas simples:** a interface chama `database/` diretamente quando só precisa ler ou cadastrar matérias e conteúdos, sem regra adicional.

## 4. Histórico de alterações

| Versão | Data | Alteração |
|---|---|---|
| 1.0.0 | 2026-12-29 | Criação do documento. |
| 1.1.0 | 2026-12-29 | Camadas implementadas. |
