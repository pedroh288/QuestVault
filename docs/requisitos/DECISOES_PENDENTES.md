# Decisões pendentes

| Campo | Informação |
|---|---|
| Identificador | DOC-005 |
| Data | 2026-12-29 |
| Versão do documento | 1.1.0 |
| Responsável | @pedroh288 |
| Estado | Aberto |

As sugestões abaixo orientam a escolha, mas **não são decisões**. Ao decidir, registre um ADR quando o impacto for duradouro e atualize os documentos afetados.

| ID | Pergunta | Situação atual | Sugestão | Afeta |
|---|---|---|---|---|
| DP-04 | O que fazer ao excluir ou renomear registros em uso? | **Provisório:** o sistema recusa a exclusão de questões em uso. Matérias e conteúdos não podem ser editados nem excluídos. | Manter a recusa e avaliar o arquivamento depois. | RF-006, RN-015 |
| DP-06 | Questão em branco conta como erro? | **Provisório:** segue a sugestão. | Contar como incorreta e identificar como "em branco". | RN-011 |
| DP-07 | O simulado terá limite de tempo, cancelamento ou troca de resposta? | Nenhum dos três existe. | Deixar os três fora da primeira versão. | UC-11, EST-02 |
| DP-08 | Uma questão com histórico pode ter o gabarito alterado? | **Provisório:** o sistema recusa qualquer edição de questão em uso. | Permitir ajustes de texto e impedir mudança de gabarito. | RF-006, EST-01 |
| DP-09 | Um acerto por chute pode ser marcado? | A regra atual só classifica erros. | Manter a regra e usar a observação para registrar o chute. | RN-012 |
| DP-10 | O tempo de resolução será registrado? | Não existe esse dado. | Tratar como dado opcional futuro. | RF-009 |
| DP-11 | Haverá importação e exportação? | Existem pastas locais vazias `imports/` e `exports/`; não há requisito. | Definir o objetivo antes de incluir no escopo. | Escopo |
| DP-12 | A organização em camadas proposta será adotada? | **Provisório:** segue a sugestão; `models/` e `repositories/`, citadas em `notes.md`, não foram criadas. | Adotar a [Arquitetura planejada](../arquitetura/ARQUITETURA_PLANEJADA.md), mantendo `database/` como persistência. | RNF-008 |

"Provisório" indica que foi preciso adotar um comportamento para o sistema funcionar. Ele segue a sugestão ou é o mais restritivo, e só vale até a resposta do responsável.

## Decisões resolvidas

| ID | Decisão do responsável | Data |
|---|---|---|
| DP-01 | Cinco níveis. As duas questões cadastradas eram testes e foram excluídas, sem conversão. | 2026-12-29 |
| DP-02 | Quiz e simulado se diferenciam pelo momento da correção (ADR-003). | 2026-12-29 |
| DP-03 | A tentativa se liga à questão do simulado (ADR-004). | 2026-12-29 |
| DP-05 | Mínimo de duas alternativas e uma correta; verdadeiro ou falso com V e F. | 2026-12-29 |

## Histórico de alterações

| Versão | Data | Alteração |
|---|---|---|
| 1.0.0 | 2026-12-29 | Criação do documento. |
| 1.1.0 | 2026-12-29 | DP-01, DP-02, DP-03 e DP-05 resolvidas; comportamentos provisórios indicados. |
