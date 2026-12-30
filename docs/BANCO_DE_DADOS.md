# Banco de Dados

O modelo conceitual está em [Modelo de dados](arquitetura/MODELO_DE_DADOS.md). Este documento descreve o banco em si.

## Localização e versão

O arquivo é `data/questvault.db`, criado na primeira execução e ignorado pelo Git. A versão do esquema fica em `PRAGMA user_version`; a atual é a 1. Toda conexão ativa as chaves estrangeiras.

## Inicialização e migração

`inicializar_banco()` é chamada a cada execução:

| Situação | O que acontece |
| --- | --- |
| Banco novo | Cria as tabelas de `database/schema.sql`. |
| Banco na versão atual | Nada. |
| Banco anterior à versão 1, sem questões | Copia para `questvault-antes-da-v1.db` e recria as tabelas de questões e tentativas. Matérias, conteúdos e simulados são mantidos. |
| Banco anterior à versão 1, com questões | Recusa e não altera nada, porque a escala antiga de dificuldade não tem conversão definida. |
| Banco de versão mais nova | Recusa. |

Para mudar o esquema, altere `schema.sql`, aumente `VERSAO_ESQUEMA` e acrescente o passo de migração em `connection.py`, com teste.

## Tabelas

| Tabela | Finalidade | Regras importantes |
| --- | --- | --- |
| `materias` | Áreas de estudo. | Nome único. |
| `conteudos` | Assuntos de uma matéria. | Nome único na matéria. |
| `questoes` | Enunciado, classificação, origem e resolução. | Dificuldade de 1 a 5; tipo `multipla_escolha` ou `verdadeiro_falso`. |
| `alternativas` | Opções de resposta. | Letra única e no máximo uma correta por questão; excluídas com a questão. |
| `tentativas` | Respostas dadas. | `simulado_questao_id` só em quiz ou simulado, sem repetição e da mesma questão. |
| `tentativa_erros` | Tipos de erro. | Sete categorias, sem repetição por tentativa. |
| `simulados` | Quizzes (`treino`) e simulados. | Aberto enquanto `finalizado_em` for nulo. |
| `simulado_questoes` | Questões e ordem. | Questão e posição únicas em cada simulado. |

## Datas

São gravadas em UTC e convertidas para o horário local nas listagens.

## Cópia de segurança

Com o programa fechado, copie `data/questvault.db`. O QuestVault não faz cópias periódicas.
