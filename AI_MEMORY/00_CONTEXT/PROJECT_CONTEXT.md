---
tipo: contexto-projeto
status: verified
atualizado_em: "2026-12-29"
responsavel: "@pedroh288"
---
# Contexto do projeto

> Porta de entrada para uma IA. Atualize fatos estáveis; não registre decisões ou tarefas detalhadas aqui.

## Identidade
- Nome: QuestVault
- Repositório: `questvault`
- Tipo: SOFTWARE
- Responsável: @pedroh288

## Objetivo e problema
- Objetivo: armazenar, organizar e reutilizar questões, com aprendizagem baseada na análise dos próprios erros.
- Problema resolvido: saber só quantas questões foram acertadas não mostra por que as outras foram erradas nem o que revisar.
- Público-alvo: uso pessoal, por uma pessoa.

## Escopo funcional
- Funcionalidades do escopo inicial: matérias e conteúdos; questões e alternativas; resolução e correção; tentativas; classificação de erros; quizzes; simulados; histórico; desempenho básico.
- Possibilidades futuras: questões discursivas, revisão automática, recomendação, estatísticas detalhadas, inteligência artificial, geração assistida de questões e interface gráfica ou web.
- Fora do escopo: várias pessoas, autenticação e sincronização em nuvem, que não foram solicitadas.
- Restrições: Python, SQLite e terminal na primeira versão. O DEKU_IA é referência de organização, nunca de funcionalidades.

## Regras de negócio essenciais
- Dificuldade em cinco níveis, de muito fácil a muito difícil.
- Tipos de questão: múltipla escolha e verdadeiro ou falso.
- Tipos de erro: conceito, fórmula, cálculo, interpretação, atenção, estratégia e chute; só para tentativas incorretas.
- Lista completa, com o que é confirmado, existente ou proposto: [REGRAS_DE_NEGOCIO.md](../../docs/requisitos/REGRAS_DE_NEGOCIO.md).

## Estrutura geral
- `docs/requisitos/`: escopo, requisitos, regras, casos de uso e pendências.
- `docs/arquitetura/`: modelo de dados, arquitetura e diagramas.
- `docs/decisoes/`: ADRs.
- `main.py`, `interface/`, `services/`, `database/` e `utils/`: código.
- `tests/`: testes automatizados.

## Referências
- Estado atual: [CURRENT_STATE.md](CURRENT_STATE.md)
- Arquitetura: [ARCHITECTURE.md](ARCHITECTURE.md)
- Stack: [TECH_STACK.md](TECH_STACK.md)
- Documentação oficial do projeto: [docs/README.md](../../docs/README.md)
