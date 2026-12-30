# Requisitos

| Campo | Informação |
|---|---|
| Identificador | DOC-002 |
| Data | 2026-12-29 |
| Versão do documento | 1.2.0 |
| Responsável | @pedroh288 |
| Estado | Proposto; aguarda revisão humana |
| Fontes | [Visão geral](VISAO_GERAL.md), [Regras de negócio](REGRAS_DE_NEGOCIO.md) |

As classificações estão definidas na [Visão geral](VISAO_GERAL.md#4-como-ler-o-estado-das-informações). A situação de cada requisito está na [matriz de rastreabilidade](RASTREABILIDADE.md#2-situação-da-implementação).

## 1. Requisitos funcionais do escopo inicial

| ID | Requisito | Classificação | Regras |
|---|---|---|---|
| RF-001 | O sistema deve permitir cadastrar e consultar matérias. | Confirmada | RN-001 |
| RF-002 | O sistema deve permitir cadastrar e consultar conteúdos de uma matéria. | Confirmada | RN-002 |
| RF-003 | O sistema deve permitir cadastrar uma questão com conteúdo, enunciado, tipo, dificuldade, gabarito e, quando houver, resolução e origem. | Confirmada | RN-003 a RN-006, RN-009 |
| RF-004 | O sistema deve permitir cadastrar as alternativas de uma questão e indicar a correta. | Confirmada | RN-007, RN-008 |
| RF-005 | O sistema deve permitir consultar questões e filtrá-las por matéria, conteúdo e dificuldade. | Confirmada | RN-003, RN-005 |
| RF-006 | O sistema deve permitir editar e excluir questões. | Confirmada; limites pendentes (DP-04, DP-08) | RN-015 |
| RF-007 | O sistema deve permitir resolver uma questão avulsa. | Confirmada | RN-020 |
| RF-008 | O sistema deve corrigir a resposta de uma questão objetiva comparando-a com o gabarito. | Confirmada | RN-007 |
| RF-009 | O sistema deve registrar cada resposta como uma nova tentativa, com questão, resposta, resultado, data e horário. | Confirmada | RN-010, RN-011 |
| RF-010 | O sistema deve permitir classificar o erro de uma tentativa incorreta. | Confirmada | RN-012 a RN-014 |
| RF-011 | O sistema deve permitir consultar o histórico de tentativas, geral e por questão. | Confirmada | RN-010 |
| RF-012 | O sistema deve selecionar questões para quizzes e simulados por matéria, conteúdo e dificuldade. | Confirmada | RN-016 |
| RF-013 | O sistema deve permitir criar e realizar quizzes. | Confirmada (ADR-003) | RN-016, RN-017 |
| RF-014 | O sistema deve permitir criar simulados. | Confirmada | RN-016 |
| RF-015 | O sistema deve permitir realizar, interromper, retomar e finalizar um simulado. | Realização confirmada; interrupção e retomada propostas | RN-017, RN-018 |
| RF-016 | O sistema deve permitir consultar o resultado de quizzes e simulados realizados. | Confirmada (ADR-004) | RN-018, RN-019 |
| RF-017 | O sistema deve mostrar o desempenho básico: total de tentativas, acertos, erros e aproveitamento. | Confirmada | RN-019 |
| RF-018 | O sistema deve aceitar os comandos `/ajuda`, `/status` e `/versão` em qualquer pergunta, sem interromper o que está em andamento. | Confirmada; aceitar em qualquer pergunta é proposta | — |

## 2. Requisitos funcionais futuros

Não fazem parte do escopo inicial. Cada um precisará de detalhamento próprio antes de ser desenvolvido.

| ID | Possibilidade | Observação |
|---|---|---|
| RF-F01 | Questões discursivas | Prevista pelo responsável para evolução futura. A forma de correção não foi definida. |
| RF-F02 | Revisão automática de questões erradas | Usaria o histórico e os tipos de erro. |
| RF-F03 | Recomendação de questões | Usaria o histórico. |
| RF-F04 | Estatísticas detalhadas de desempenho | Por matéria, conteúdo, dificuldade e tipo de erro. |
| RF-F05 | Integração com inteligência artificial | Sem tecnologia ou fornecedor definido. |
| RF-F06 | Geração assistida de questões | Depende de RF-F05. |
| RF-F07 | Interface gráfica ou web | Não obrigatória na primeira versão. |

## 3. Requisitos não funcionais

| ID | Categoria | Requisito | Classificação | Como verificar |
|---|---|---|---|---|
| RNF-001 | Tecnologia | O sistema deve ser desenvolvido em Python. | Confirmada | Inspeção do código. |
| RNF-002 | Dados | Os dados devem ser armazenados em SQLite. | Confirmada | Inspeção do banco local. |
| RNF-003 | Usabilidade | A interface inicial deve funcionar no terminal. | Confirmada | Execução dos casos de uso no terminal. |
| RNF-004 | Operação | As funções do escopo inicial devem funcionar sem internet. | Proposta | Execução sem conexão de rede. |
| RNF-005 | Integridade | Uma operação que grave vários registros deve gravar todos ou nenhum. | Proposta | Teste com falha provocada no meio da gravação. |
| RNF-006 | Integridade | As chaves estrangeiras devem ser verificadas em toda conexão. | Existente | Teste com referência inexistente. |
| RNF-007 | Usabilidade | Mensagens de erro devem dizer, em português, o que corrigir, sem expor erros internos do banco. | Proposta | Revisão das mensagens nos fluxos alternativos. |
| RNF-008 | Manutenção | As regras de negócio não devem depender da interface, para permitir outra interface no futuro. | Proposta | Inspeção das dependências entre camadas. |
| RNF-009 | Privacidade | O banco local não deve ser versionado no Git. | Existente | `data/` presente no `.gitignore`. |
| RNF-010 | Qualidade | Cada regra de negócio deve ter ao menos um teste automatizado. | Proposta | Relação entre testes e [rastreabilidade](RASTREABILIDADE.md). |

Metas numéricas, como tempo de resposta e volume de dados, não foram definidas pelo responsável.

## 4. Histórico de alterações

| Versão | Data | Alteração |
|---|---|---|
| 1.0.0 | 2026-12-29 | Criação do documento. |
| 1.1.0 | 2026-12-29 | ADR-003 e ADR-004 aprovados. |
| 1.2.0 | 2026-12-30 | RF-018, comandos com barra. |
