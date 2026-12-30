# Decisões pendentes

| Campo | Informação |
|---|---|
| Identificador | DOC-005 |
| Data | 2026-12-29 |
| Versão do documento | 1.0.0 |
| Responsável | @pedroh288 |
| Estado | Aberto |

As sugestões abaixo orientam a escolha, mas **não são decisões**. Ao decidir, registre um ADR quando o impacto for duradouro e atualize os documentos afetados.

| ID | Pergunta | Situação atual | Sugestão | Afeta |
|---|---|---|---|---|
| DP-01 | Como passar da dificuldade 1–3 para os cinco níveis? | O esquema e `questoes.py` aceitam só 1 a 3. | Converter 1→2, 2→3 e 3→4 e revisar as questões já cadastradas. | RN-005 |
| DP-02 | Quiz e simulado se diferenciam pelo momento da correção? | O esquema tem os modos `treino` e `simulado`, sem comportamento definido. | Aprovar o [ADR-003](../decisoes/ADR-003-diferenca-entre-quiz-e-simulado.md). | RN-017 |
| DP-03 | Como ligar uma tentativa ao simulado em que ocorreu? | Não há ligação no esquema. | Aprovar o [ADR-004](../decisoes/ADR-004-vinculo-entre-tentativa-e-simulado.md). | RF-016 |
| DP-04 | O que fazer ao excluir ou renomear registros em uso? | Questões com tentativa ou em simulado são protegidas pelo banco. Matérias e conteúdos não têm operação de edição ou exclusão. | Manter a recusa e avaliar o arquivamento depois. | RF-006, RN-015 |
| DP-05 | Quais os limites de alternativas e como guardar verdadeiro ou falso? | O banco aceita qualquer quantidade, inclusive nenhuma correta. | Mínimo de duas; verdadeiro ou falso com as alternativas V e F. | RN-007 |
| DP-06 | Questão em branco conta como erro? | A resposta pode ser nula, mas o resultado é obrigatório. | Contar como incorreta e identificar como "em branco". | RN-011 |
| DP-07 | O simulado terá limite de tempo, cancelamento ou troca de resposta? | Não definido. | Deixar os três fora da primeira versão. | UC-11, EST-02 |
| DP-08 | Uma questão com histórico pode ter o gabarito alterado? | Não definido; não há edição no código. | Permitir ajustes de texto e impedir mudança de gabarito. | RF-006, EST-01 |
| DP-09 | Um acerto por chute pode ser marcado? | A regra atual só classifica erros. | Manter a regra e usar a observação para registrar o chute. | RN-012 |
| DP-10 | O tempo de resolução será registrado? | Não existe esse dado. | Tratar como dado opcional futuro. | RF-009 |
| DP-11 | Haverá importação e exportação? | Existem pastas locais vazias `imports/` e `exports/`; não há requisito. | Definir o objetivo antes de incluir no escopo. | Escopo |
| DP-12 | A organização em camadas proposta será adotada? | `services/` e `interface/` estão vazias; `notes.md` cita também `models/` e `repositories/`. | Adotar a [Arquitetura planejada](../arquitetura/ARQUITETURA_PLANEJADA.md), mantendo `database/` como persistência. | RNF-008 |

DP-01, DP-02, DP-03 e DP-05 devem ser resolvidas antes de iniciar a implementação, pois mudam o banco de dados ou os fluxos principais.

## Histórico de alterações

| Versão | Data | Alteração |
|---|---|---|
| 1.0.0 | 2026-12-29 | Criação do documento. |
