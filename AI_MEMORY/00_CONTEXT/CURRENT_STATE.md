---
tipo: estado-atual
status: verified
atualizado_em: "2026-12-30 -03:00"
responsavel: "@pedroh288"
---
# Estado atual

> Resumo curto, atualizado ao final de mudanças relevantes. Evidências devem apontar para arquivos, commits ou registros.

## Situação geral
Versão atual: 0.3.0, sem push. A 0.1.0 foi a primeira que funcionou. O escopo inicial funciona no terminal (`python main.py`). Principal risco: regras adotadas de forma provisória ainda podem mudar com as decisões do responsável.

## Implementado
- Matérias, conteúdos e questões; resolução e correção; classificação de erros; quizzes e simulados, com interrupção e retomada; histórico e desempenho básico.
- Banco na versão 1, com migração (`database/connection.py`).
- Interface em Textual, com conversa, painel de opções e atalhos (ADR-005).
- Comandos `/ajuda`, `/status` e `/versão` (`interface/comandos.py`).
- 41 testes automatizados em `tests/`, aprovados em 2026-12-30.
- Situação de cada requisito: [RASTREABILIDADE.md](../../docs/requisitos/RASTREABILIDADE.md#2-situação-da-implementação).

## Em desenvolvimento
- Nada em andamento.

## Pendente
- Oito decisões: [DECISOES_PENDENTES.md](../../docs/requisitos/DECISOES_PENDENTES.md). DP-04, DP-06, DP-08 e DP-12 têm comportamento provisório.
- Edição e exclusão de matérias e conteúdos.
- Escolher as próximas sugestões de comandos: [sugestões_IA.md](../../docs/sugestões_IA.md).

## Problemas conhecidos
- Nenhum bug conhecido. Ver [KNOWN_ISSUES.md](../01_WORKFLOW/KNOWN_ISSUES.md).

## Última atividade relevante
2026-12-30: comandos com barra. Ver LOG-004 em [DEVELOPMENT_LOG.md](../../docs/DEVELOPMENT_LOG.md).

## Próxima tarefa prioritária
- Tarefa: usar o sistema com questões reais e responder às decisões com comportamento provisório.
- Motivo: confirmar as regras antes da 1.0.0.
- Dependências: responsável.
