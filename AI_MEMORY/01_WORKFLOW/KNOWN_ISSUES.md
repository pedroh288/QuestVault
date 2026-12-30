---
tipo: problemas-conhecidos
status: verified
atualizado_em: "2026-12-29"
---
# Problemas conhecidos

Nenhum bug conhecido. As divergências encontradas em 2026-12-29 entre o código antigo e o plano foram corrigidas:

| ID | Descrição | Estado | Registro oficial |
|---|---|---|---|
| DIV-001 | Dificuldade aceitava só 1 a 3 | corrigido | DP-01 |
| DIV-002 | Tentativas não se ligavam a simulados | corrigido | ADR-004 |
| DIV-003 | Questão podia ter nenhuma ou várias alternativas corretas | corrigido | RN-007 |
| DIV-004 | Era possível classificar uma tentativa correta | corrigido | RN-012 |
| DIV-005 | Questão e alternativas eram gravadas separadamente | corrigido | RN-009 |

Cuidado: os scripts de `test/`, não versionados, gravam no banco real. Os testes automatizados ficam em `tests/`.
