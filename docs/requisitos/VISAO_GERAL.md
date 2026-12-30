# Visão geral, objetivos e escopo

| Campo | Informação |
|---|---|
| Identificador | DOC-001 |
| Data | 2026-12-29 |
| Versão do documento | 1.0.0 |
| Responsável | @pedroh288 |
| Estado | Proposto; aguarda revisão humana |
| Fontes | Definições do responsável em 2026-12-29, `database/schema.sql` |

## 1. Apresentação

O QuestVault é um sistema pessoal para armazenar, organizar e reutilizar questões de estudo, com foco na aprendizagem a partir dos próprios erros.

> Não basta saber quantas questões foram acertadas. É importante entender por que as questões foram erradas e utilizar essa informação para melhorar.

## 2. Objetivos

| ID | Objetivo |
|---|---|
| OBJ-01 | Manter um acervo próprio de questões, organizado por matéria e conteúdo. |
| OBJ-02 | Permitir a resolução de questões avulsas, em quizzes e em simulados. |
| OBJ-03 | Guardar todas as tentativas, sem perder as anteriores. |
| OBJ-04 | Revelar a natureza dos erros, e não só a quantidade. |
| OBJ-05 | Mostrar o desempenho e apoiar revisões posteriores. |

## 3. Usuário

Há um único ator: o **Usuário**, que cadastra, resolve e consulta as próprias questões. O sistema é pessoal; contas e perfis não fazem parte do escopo.

## 4. Como ler o estado das informações

Toda a documentação usa a mesma classificação:

| Classificação | Significado |
|---|---|
| **Confirmada** | Definida pelo responsável. |
| **Existente** | Observada no código ou no esquema do repositório; não foi redefinida aqui. |
| **Proposta** | Sugestão desta documentação. Só vale após aprovação do responsável. |
| **Hipótese** | Suposição ainda sem confirmação. |
| **Pendente** | Depende de escolha do responsável; listada em [Decisões pendentes](DECISOES_PENDENTES.md). |
| **Futura** | Possibilidade fora do escopo inicial. |

## 5. Escopo inicial

- Matérias, conteúdos, questões e alternativas.
- Questões de múltipla escolha e de verdadeiro ou falso, com cinco níveis de dificuldade.
- Resolução, correção e registro de tentativas.
- Classificação dos erros em sete tipos.
- Quizzes e simulados, com seleção por matéria, conteúdo e dificuldade.
- Histórico e desempenho básico: total, acertos, erros e aproveitamento.
- Interface de terminal, em Python, com dados em SQLite.

## 6. Possibilidades futuras

Fora do escopo inicial e sem compromisso de implementação: questões discursivas, revisão automática, recomendação de questões, estatísticas detalhadas, integração com inteligência artificial, geração assistida de questões e interface gráfica ou web.

## 7. Fora do escopo

Uso por várias pessoas, autenticação e sincronização em nuvem não foram solicitados. Incluí-los exige nova decisão.

## 8. Situação do software

O projeto está em planejamento e **não há aplicação utilizável**: `main.py` está vazio e não existe interface. O repositório contém uma camada inicial de persistência em `database/`, anterior a esta documentação. Ela difere do plano em alguns pontos, listados no [Modelo de dados](../arquitetura/MODELO_DE_DADOS.md#5-diferenças-em-relação-ao-esquema-existente).

## 9. Histórico de alterações

| Versão | Data | Alteração |
|---|---|---|
| 1.0.0 | 2026-12-29 | Criação do documento. |
