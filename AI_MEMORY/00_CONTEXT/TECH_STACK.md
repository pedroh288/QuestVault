---
tipo: stack-tecnologica
status: verified
atualizado_em: "2026-12-29"
---
# Stack tecnológica

| Categoria | Tecnologia | Versão | Estado | Uso | Fonte |
|---|---|---|---|---|---|
| Linguagem | Python | 3.13 no ambiente local; mínima não definida | utilizada | Aplicação, só com a biblioteca padrão | ADR-002 |
| Banco de dados | SQLite, pelo módulo `sqlite3` | A do Python local | utilizada | Dados locais em `data/questvault.db` | ADR-002 |
| Interface | Terminal | `input` e `print`, sem biblioteca | utilizada | Primeira interface | ADR-002 |
| Testes | `unittest` | Biblioteca padrão | utilizada | `python -m unittest` | `docs/DESENVOLVIMENTO.md` |
| Ferramenta | Git e Commitizen | Commitizen 4.16.3 no ambiente local | utilizada | Histórico e mensagens de commit | `CONVENTIONS.md` |
| Ferramenta | PlantUML | 1.2025.4 | utilizada | Exportação dos diagramas; não é dependência da aplicação | `docs/arquitetura/diagramas/README.md` |

Interface gráfica, web e inteligência artificial são possibilidades futuras, sem tecnologia escolhida. Não apresente tecnologia planejada como fato.
