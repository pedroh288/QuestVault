# Diagramas de estados

| Campo | Informação |
|---|---|
| Identificador | DIAG-005 |
| Data | 2026-12-29 |
| Versão do documento | 1.0.0 |
| Versão representada | Em desenvolvimento; nenhuma versão lançada |
| Estado | Proposto; aguarda revisão humana |
| Fontes | [Regras de negócio](../../requisitos/REGRAS_DE_NEGOCIO.md), [Modelo de dados](../MODELO_DE_DADOS.md) |

Os estados são **derivados** dos dados e não exigem um campo próprio no banco.

## EST-01 — Questão

O uso da questão muda o que se pode fazer com ela: só uma questão sem uso pode ser excluída.

![EST-01 — Questão](EST-01-questao.svg)

Fonte: [EST-01-questao.puml](EST-01-questao.puml)

## EST-02 — Simulado e quiz

O estado vem das respostas registradas e da data de finalização. Distinguir "Criado" de "Em andamento" depende do [ADR-004](../../decisoes/ADR-004-vinculo-entre-tentativa-e-simulado.md). O quiz é finalizado após a última resposta; o simulado, por confirmação do usuário.

![EST-02 — Simulado e quiz](EST-02-simulado.svg)

Fonte: [EST-02-simulado.puml](EST-02-simulado.puml)

## Entidades sem diagrama de estados

- **Tentativa:** nasce concluída, com resposta e resultado que não mudam. Receber tipos de erro depois apenas complementa o registro e já está no ATV-03.
- **Materia, Conteudo, Alternativa e SimuladoQuestao:** não têm transições relevantes.

## Histórico de alterações

| Versão | Data | Alteração |
|---|---|---|
| 1.0.0 | 2026-12-29 | Criação do documento. |
