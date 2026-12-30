# Arquitetura planejada

| Campo | Informação |
|---|---|
| Identificador | DOC-009 |
| Data | 2026-12-29 |
| Versão do documento | 1.0.0 |
| Responsável | @pedroh288 |
| Estado | Proposto; aguarda decisão (DP-12) |
| Fontes | [Requisitos](../requisitos/REQUISITOS.md), [ADR-002](../decisoes/ADR-002-tecnologias-iniciais.md) |

Tecnologias e interface inicial estão confirmadas no ADR-002. **A divisão em camadas abaixo é uma proposta.**

## 1. Camadas

| Camada | Responsabilidade | Não deve | Situação |
|---|---|---|---|
| Interface | Receber comandos e mostrar resultados no terminal. | Conter regras de negócio ou SQL. | Não existe; pasta `interface/` vazia |
| Serviços | Conduzir os casos de uso e aplicar as regras de negócio. | Depender do terminal. | Não existe; pasta `services/` vazia |
| Persistência | Ler e gravar dados, com transações. | Decidir regras de fluxo. | Parcial, em `database/` |
| SQLite | Guardar os dados e garantir a integridade. | — | Esquema em `database/schema.sql` |

As dependências seguem uma só direção: Interface → Serviços → Persistência → SQLite. Assim, uma interface gráfica ou web futura poderia usar os mesmos serviços (RNF-008).

## 2. Serviços conceituais

São os participantes dos [diagramas de sequência](diagramas/SEQUENCIA.md). Os nomes descrevem responsabilidades e não fixam nomes de módulos ou classes.

| Serviço | Casos de uso |
|---|---|
| Questões | UC-01, UC-02, UC-03 |
| Resolução | UC-04, UC-05, UC-06 |
| Histórico | UC-07, UC-12 |
| Simulados | UC-08, UC-09, UC-10, UC-11 |

## 3. Pontos de atenção

- **Transações:** hoje cada função de `database/` abre e fecha a própria conexão. Gravar questão e alternativas juntas (RN-009) exigirá compartilhar uma transação.
- **Migração:** as mudanças do [Modelo de dados](MODELO_DE_DADOS.md#5-diferenças-em-relação-ao-esquema-existente) precisam preservar o banco local.
- **Mensagens:** falhas de integridade nem sempre são convertidas em mensagens claras (RNF-007).

## 4. Histórico de alterações

| Versão | Data | Alteração |
|---|---|---|
| 1.0.0 | 2026-12-29 | Criação do documento. |
