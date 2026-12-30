# Regras de negócio

| Campo | Informação |
|---|---|
| Identificador | DOC-003 |
| Data | 2026-12-29 |
| Versão do documento | 1.1.0 |
| Responsável | @pedroh288 |
| Estado | Proposto; aguarda revisão humana |
| Fontes | Definições do responsável em 2026-12-29, `database/schema.sql` |

As classificações estão definidas na [Visão geral](VISAO_GERAL.md#4-como-ler-o-estado-das-informações). "Existente" indica uma regra que o código aplicava antes do planejamento. Todas as regras desta lista estão implementadas; as marcadas como "Proposta" ainda aguardam a confirmação do responsável e podem mudar.

## 1. Organização

| ID | Regra | Classificação |
|---|---|---|
| RN-001 | A matéria tem nome obrigatório e único. | Existente |
| RN-002 | O conteúdo pertence a uma única matéria e seu nome não se repete dentro dela. | Existente |
| RN-003 | A questão pertence a um único conteúdo. A matéria da questão é a matéria desse conteúdo. | Existente |

## 2. Questões

| ID | Regra | Classificação |
|---|---|---|
| RN-004 | Conteúdo, enunciado, dificuldade e tipo são obrigatórios. Resolução, fonte, prova, ano e especificação são opcionais. | Existente |
| RN-005 | A dificuldade usa cinco níveis: 1 muito fácil, 2 fácil, 3 médio, 4 difícil e 5 muito difícil. | Confirmada |
| RN-006 | O tipo é múltipla escolha ou verdadeiro ou falso. Discursiva é evolução futura. | Confirmada |
| RN-007 | Uma questão objetiva tem ao menos duas alternativas e exatamente uma correta, que é o gabarito. Em verdadeiro ou falso, as alternativas são V e F. | Confirmada (DP-05) |
| RN-008 | A letra da alternativa não se repete na mesma questão. | Existente |
| RN-009 | A questão e suas alternativas são gravadas juntas: ou tudo é salvo, ou nada é. | Proposta |

## 3. Tentativas

| ID | Regra | Classificação |
|---|---|---|
| RN-010 | Cada resposta gera uma nova tentativa. Resposta, resultado e data de tentativas anteriores não são alterados. | Proposta |
| RN-011 | Questão, resultado, data e horário são obrigatórios. Resposta e observação são opcionais; tentativa sem resposta é "em branco" e conta como incorreta. | Obrigatoriedade existente; contagem proposta (DP-06) |
| RN-020 | Gabarito e resolução não são mostrados antes da resposta. | Proposta |

## 4. Classificação dos erros

| ID | Regra | Classificação |
|---|---|---|
| RN-012 | Só tentativas incorretas recebem tipo de erro. | Confirmada; "chute" em acertos é pendente (DP-09) |
| RN-013 | Os tipos são conceito, fórmula, cálculo, interpretação, atenção, estratégia e chute. Uma tentativa pode ter mais de um, sem repetição. | Tipos confirmados; mais de um por tentativa é existente |
| RN-014 | A classificação é opcional no momento da correção e pode ser feita depois, pelo histórico. | Proposta |

Significado de cada tipo, como proposta de uso consistente:

| Tipo | Quando usar |
|---|---|
| Conceito | O assunto não era conhecido ou foi entendido errado. |
| Fórmula | A fórmula foi esquecida ou trocada. |
| Cálculo | O caminho estava certo, mas a conta não. |
| Interpretação | O enunciado ou uma alternativa foi entendido de outra forma. |
| Atenção | Houve distração, como marcar a letra errada. |
| Estratégia | O caminho escolhido não levava à resposta. |
| Chute | A resposta foi dada sem saber resolver. |

## 5. Quizzes e simulados

| ID | Regra | Classificação |
|---|---|---|
| RN-016 | Quiz e simulado têm ao menos uma questão. Cada questão aparece uma vez e ocupa uma posição única. | Unicidade existente; mínimo proposto |
| RN-017 | No quiz, o resultado aparece após cada resposta. No simulado, só após a finalização; até lá, as respostas ficam fora do histórico e do desempenho. | Confirmada ([ADR-003](../decisoes/ADR-003-diferenca-entre-quiz-e-simulado.md)) |
| RN-018 | Quiz ou simulado finalizado não recebe novas respostas. Para refazer, cria-se outro. A classificação dos erros continua permitida. | Proposta |

## 6. Histórico, desempenho e exclusão

| ID | Regra | Classificação |
|---|---|---|
| RN-015 | Questão com tentativa ou presente em quiz ou simulado não pode ser excluída. | Existente por restrição do banco; política definitiva pendente (DP-04) |
| RN-019 | Aproveitamento = acertos ÷ total de tentativas × 100. Sem tentativas, o valor é zero. | Existente |

Os identificadores são permanentes; por isso a ordem numérica não acompanha as seções.

## 7. Histórico de alterações

| Versão | Data | Alteração |
|---|---|---|
| 1.0.0 | 2026-12-29 | Criação do documento. |
| 1.1.0 | 2026-12-29 | RN-005, RN-007 e RN-017 confirmadas pelo responsável. |
