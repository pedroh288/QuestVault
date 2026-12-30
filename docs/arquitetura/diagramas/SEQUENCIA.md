# Diagramas de sequência

| Campo | Informação |
|---|---|
| Identificador | DIAG-003 |
| Data | 2026-12-29 |
| Versão do documento | 1.1.0 |
| Versão representada | Em desenvolvimento; nenhuma versão lançada |
| Estado | Proposto; aguarda revisão humana |
| Fontes | [Especificação dos casos de uso](../../requisitos/ESPECIFICACAO_CASOS_DE_USO.md), [Arquitetura planejada](../ARQUITETURA_PLANEJADA.md) |

Os participantes são componentes conceituais. As mensagens descrevem a intenção e não são nomes de funções.

## SEQ-01 — Cadastro de questão

UC-02. Questão e alternativas são gravadas na mesma transação.

![SEQ-01 — Cadastro de questão](SEQ-01-cadastro-de-questao.svg)

Fonte: [SEQ-01-cadastro-de-questao.puml](SEQ-01-cadastro-de-questao.puml)

## SEQ-02 — Resolução de questão

UC-04. O gabarito só chega à interface depois da resposta.

![SEQ-02 — Resolução de questão](SEQ-02-resolucao-de-questao.svg)

Fonte: [SEQ-02-resolucao-de-questao.puml](SEQ-02-resolucao-de-questao.puml)

## SEQ-03 — Registro de tentativa e classificação do erro

UC-05 e UC-06. É reutilizado pelos demais fluxos de resposta. A classificação só ocorre se a tentativa tiver sido gravada.

![SEQ-03 — Registro de tentativa e classificação do erro](SEQ-03-registro-de-tentativa.svg)

Fonte: [SEQ-03-registro-de-tentativa.puml](SEQ-03-registro-de-tentativa.puml)

## SEQ-04 — Consulta de histórico

UC-07. Permite classificar depois um erro que ficou sem classificação.

![SEQ-04 — Consulta de histórico](SEQ-04-consulta-de-historico.svg)

Fonte: [SEQ-04-consulta-de-historico.puml](SEQ-04-consulta-de-historico.puml)

## SEQ-05 — Criação de simulado

UC-10. A criação de quiz (UC-08) usa a mesma seleção, sem a etapa de confirmação, e está no ATV-04.

![SEQ-05 — Criação de simulado](SEQ-05-criacao-de-simulado.svg)

Fonte: [SEQ-05-criacao-de-simulado.puml](SEQ-05-criacao-de-simulado.puml)

## SEQ-06 — Realização de simulado

UC-11. Cada resposta é gravada na hora, o que permite interromper e retomar; o resultado só aparece no final.

![SEQ-06 — Realização de simulado](SEQ-06-realizacao-de-simulado.svg)

Fonte: [SEQ-06-realizacao-de-simulado.puml](SEQ-06-realizacao-de-simulado.puml)


## Histórico de alterações

| Versão | Data | Alteração |
|---|---|---|
| 1.0.0 | 2026-12-29 | Criação do documento. |
| 1.1.0 | 2026-12-29 | ADR-004 aprovado. |
