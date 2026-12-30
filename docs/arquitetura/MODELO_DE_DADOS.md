# Modelo de dados

| Campo | Informação |
|---|---|
| Identificador | DOC-008 |
| Data | 2026-12-29 |
| Versão do documento | 1.1.0 |
| Responsável | @pedroh288 |
| Estado | Proposto; aguarda revisão humana |
| Fontes | [Regras de negócio](../requisitos/REGRAS_DE_NEGOCIO.md), `database/schema.sql` |

Descreve o modelo do domínio. O diagrama está em [Classes](diagramas/CLASSES.md).

## 1. Entidades e responsabilidades

| Entidade | Tabela | Responsabilidade |
|---|---|---|
| Materia | `materias` | Agrupar conteúdos de uma área de estudo. |
| Conteudo | `conteudos` | Classificar questões dentro de uma matéria. |
| Questao | `questoes` | Guardar enunciado, classificação, origem e resolução. |
| Alternativa | `alternativas` | Guardar uma opção de resposta e indicar se é a correta. |
| Tentativa | `tentativas` | Guardar uma resposta, seu resultado e os motivos do erro. |
| Simulado | `simulados` | Representar um quiz ou simulado e sua finalização. |
| SimuladoQuestao | `simulado_questoes` | Definir quais questões compõem o simulado e em que ordem. |

A tabela `tentativa_erros`, já existente, guarda os tipos de erro de cada tentativa. No modelo conceitual ela é o atributo de múltiplos valores `tiposErro`, e não uma oitava entidade: não tem identidade nem comportamento fora da tentativa.

## 2. Atributos

"Obr." indica preenchimento obrigatório.

| Entidade | Atributo | Tipo | Obr. | Observação |
|---|---|---|---|---|
| Todas | id | Inteiro | sim | Identificador gerado pelo banco |
| Materia | nome | Texto | sim | Único |
| Conteudo | nome | Texto | sim | Único na matéria |
| Questao | enunciado | Texto | sim | |
| Questao | dificuldade | Dificuldade | sim | 1 a 5 |
| Questao | tipo | TipoQuestao | sim | Múltipla escolha ou verdadeiro ou falso |
| Questao | resolucao | Texto | não | |
| Questao | fonte, prova, especificacao | Texto | não | Origem; já existentes no esquema |
| Questao | ano | Inteiro | não | Já existente no esquema |
| Questao | criadaEm | Data e hora | sim | Automática |
| Alternativa | letra | Texto | sim | Única na questão |
| Alternativa | texto | Texto | sim | |
| Alternativa | correta | Booleano | sim | Define o gabarito |
| Tentativa | resposta | Texto | não | Ausente quando em branco |
| Tentativa | acertou | Booleano | sim | |
| Tentativa | tiposErro | TipoErro, vários | não | Só em tentativa incorreta |
| Tentativa | observacao | Texto | não | |
| Tentativa | respondidaEm | Data e hora | sim | Automática |
| Simulado | nome | Texto | sim | |
| Simulado | modo | ModoSimulado | sim | Treino (quiz) ou simulado |
| Simulado | criadoEm | Data e hora | sim | Automática |
| Simulado | finalizadoEm | Data e hora | não | Vazio enquanto aberto |
| SimuladoQuestao | ordem | Inteiro | sim | Única no simulado |

## 3. Relacionamentos

| Relacionamento | Multiplicidade | Observação |
|---|---|---|
| Materia — Conteudo | 1 para 0..* | |
| Conteudo — Questao | 1 para 0..* | |
| Questao — Alternativa | 1 para 0..* | Composição. Questões objetivas exigem ao menos duas (RN-007) |
| Questao — Tentativa | 1 para 0..* | |
| Simulado — SimuladoQuestao | 1 para 1..* | Composição. O mínimo de uma é garantido pelo código |
| Questao — SimuladoQuestao | 1 para 0..* | |
| SimuladoQuestao — Tentativa | 0..1 para 0..1 | Só em quiz ou simulado; [ADR-004](../decisoes/ADR-004-vinculo-entre-tentativa-e-simulado.md) |

## 4. Dados derivados

Não devem ser gravados, porque podem ser calculados:

- **Matéria da questão:** vem do conteúdo.
- **Gabarito:** alternativa marcada como correta.
- **Aproveitamento:** calculado das tentativas (RN-019).
- **Estados de questão e simulado:** ver [Estados](diagramas/ESTADOS.md).

## 5. Correspondência com o banco

O arquivo `database/schema.sql`, na versão 1, segue este modelo. O banco garante, além das chaves:

- dificuldade de 1 a 5;
- no máximo uma alternativa correta por questão;
- no máximo uma tentativa por questão de simulado, sempre da mesma questão;
- datas automáticas obrigatórias.

O mínimo de duas alternativas, a existência de uma correta, o mínimo de uma questão por simulado e a classificação só de tentativas incorretas são garantidos pelo código, não pelo banco.

## 6. Histórico de alterações

| Versão | Data | Alteração |
|---|---|---|
| 1.0.0 | 2026-12-29 | Criação do documento. |
| 1.1.0 | 2026-12-29 | Banco na versão 1, alinhado ao modelo. |
