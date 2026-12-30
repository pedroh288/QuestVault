---
tipo: estado-atual
status: verified
atualizado_em: "2026-12-29 23:30 -03:00"
responsavel: "@pedroh288"
---
# Estado atual

> Resumo curto, atualizado ao final de mudanças relevantes. Evidências devem apontar para arquivos, commits ou registros.

## Situação geral
Planejamento e documentação. Não há aplicação utilizável nem versão lançada. Principal risco: iniciar o desenvolvimento sem resolver as decisões que mudam o banco de dados.

## Existente no repositório
- Persistência inicial em SQLite, em `database/` (commits `2a4a40d` a `4e26526`, de 2026-11-01): matérias, conteúdos, questões, alternativas, tentativas e tipos de erro.
- Tabelas de simulados no esquema, sem código que as use.
- Documentação de planejamento e diagramas em `docs/`, aguardando revisão humana.

## Não existe
- Ponto de entrada (`main.py` está vazio), interface, serviços, quizzes, simulados e testes automatizados.

## Em desenvolvimento
- Nada em desenvolvimento.

## Pendente
- Decisões DP-01 a DP-12: [DECISOES_PENDENTES.md](../../docs/requisitos/DECISOES_PENDENTES.md).
- Aprovação do ADR-003 e do ADR-004.

## Problemas conhecidos
- Divergências entre o código e o plano: [KNOWN_ISSUES.md](../01_WORKFLOW/KNOWN_ISSUES.md).

## Última atividade relevante
2026-12-29: criação da documentação de planejamento. Ver LOG-001 em [DEVELOPMENT_LOG.md](../../docs/DEVELOPMENT_LOG.md).

## Próxima tarefa prioritária
- Tarefa: revisar a documentação e resolver DP-01, DP-02, DP-03 e DP-05.
- Motivo: elas mudam o banco de dados ou os fluxos principais.
- Dependências: decisão do responsável.
