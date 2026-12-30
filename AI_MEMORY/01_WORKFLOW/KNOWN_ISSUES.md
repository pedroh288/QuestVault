---
tipo: problemas-conhecidos
status: verified
atualizado_em: "2026-12-29"
---
# Problemas conhecidos

Nenhum bug foi registrado oficialmente. Os itens abaixo são divergências entre o código existente e o plano, encontradas por leitura, sem execução de testes.

| ID | Descrição | Impacto | Estado | Registro oficial |
|---|---|---|---|---|
| DIV-001 | O código aceita dificuldade de 1 a 3; o plano tem cinco níveis | Exige mudar o banco e converter dados | aberto | DP-01 |
| DIV-002 | Tentativas não se ligam a simulados | Impede o resultado por simulado | aberto | DP-03, ADR-004 |
| DIV-003 | O banco aceita questão sem alternativa correta ou com várias | Impede a correção automática confiável | aberto | DP-05 |
| DIV-004 | É possível gravar tipo de erro em tentativa correta | Contraria a RN-012 | aberto | RN-012 |
| DIV-005 | Questão e alternativas são gravadas em operações separadas | Pode deixar cadastro incompleto | aberto | RN-009 |

As decisões estão em [DECISOES_PENDENTES.md](../../docs/requisitos/DECISOES_PENDENTES.md) e as regras em [REGRAS_DE_NEGOCIO.md](../../docs/requisitos/REGRAS_DE_NEGOCIO.md).
