---
tipo: convencoes
status: verified
atualizado_em: "2026-12-30"
---
# Convenções

- Idioma: português brasileiro na documentação, nas mensagens e nos identificadores do código existente.
- Vocabulário: usar os termos do [glossário](../../docs/requisitos/GLOSSARIO.md); por exemplo, "matéria", e não "disciplina".
- Nomes de documentos: `MAIUSCULAS_COM_SUBLINHADO.md`; ADRs como `ADR-002-titulo-curto.md`; diagramas como `SEQ-01-titulo-curto.puml`.
- Identificadores: OBJ, RF, RF-F, RNF, RN, UC, DP, ADR, LOG, DOC e DIAG. São sequenciais e nunca reutilizados.
- Datas: `AAAA-MM-DD`.
- Commits: Commitizen, no formato `tipo(arquivo ou pasta/): descrição em português`. A descrição começa com um substantivo, em minúscula e sem ponto final, como "adição de" ou "atualização de"; o corpo explica a mudança em uma ou duas frases. Um commit por unidade lógica.
- Branch: commits direto na `master`; criar outra só a pedido do responsável.
- Testes: `.venv/bin/python -m unittest`; cada regra nova ou corrigida tem teste, sempre em banco temporário.
- Push: somente com autorização explícita do responsável.
- Changelog: mudanças entram em "Não lançado" até a versão ser criada.
- Versões: versionamento semântico, com tag anotada `vX.Y.Z`. Cada correção gera um PATCH; cada funcionalidade ou mudança na estrutura visual, um MINOR. A 1.0.0 depende do responsável. Passos em [DESENVOLVIMENTO.md](../../docs/DESENVOLVIMENTO.md#versões).
- Formatação e lint: não definidos; seguir o estilo dos arquivos existentes.
- Documentação: as normas ficam no repositório `TEMPLATES`, em `normas_doc/`, fora deste projeto.
- Segurança e segredos: nunca versionar credenciais nem o banco local.
