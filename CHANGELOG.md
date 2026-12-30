> **Objetivo:** Registrar as mudanças relevantes realizadas em cada versão do projeto, permitindo acompanhar sua evolução de maneira clara, organizada e rastreável.

**Projeto:** QuestVault  
**Repositório:** https://github.com/pedroh288/QuestVault  
**Formato de versionamento:** Versionamento Semântico ([SemVer](https://semver.org/lang/pt-BR/))  
**Idioma:** Português Brasileiro

---

## [Não lançado]

> Alterações realizadas, mas ainda não publicadas em uma versão oficial.

Nada até o momento.

---

## [0.3.0] - 2026-12-30

> Comandos iniciados por barra.

### Adicionado

- Comandos `/ajuda`, `/status` e `/versão`, aceitos em qualquer pergunta sem interromper o que está em andamento.
- Sugestões de novos comandos, em `docs/sugestões_IA.md`.

---

## [0.2.0] - 2026-12-30

> Nova interface de terminal, com as mesmas funcionalidades.

### Adicionado

- Janela com conversa rolável, painel de opções, campo de entrada fixo e atalhos no rodapé.
- Escolha das opções por número, setas ou mouse.
- Número da versão na mensagem inicial.
- ADR-005 e LOG-003, sobre a interface.

### Modificado

- O programa passa a exigir o Textual, indicado em `requirements.txt`.
- Entradas inválidas aparecem em notificações temporárias.
- Um texto colado com várias linhas é unido em uma só.

---

## [0.1.0] - 2026-12-29

> Primeira versão que funcionou: atende ao escopo inicial no terminal.

### Adicionado

- Interface de terminal, aberta por `python main.py`.
- Cadastro completo de questões, com alternativas, filtros, edição e exclusão.
- Resolução com correção automática e classificação dos erros, na hora ou depois.
- Quizzes, com correção a cada questão, e simulados, com correção no final; os dois podem ser interrompidos e retomados.
- Migração do banco, com cópia de segurança.
- Testes automatizados, em `tests/`, e README principal.
- Visão geral, requisitos, regras de negócio, especificação dos casos de uso, glossário, matriz de rastreabilidade e decisões pendentes, em `docs/requisitos/`.
- Modelo de dados e arquitetura planejada, em `docs/arquitetura/`.
- Diagramas UML de casos de uso, classes, sequência, atividades e estados, em PlantUML e SVG, em `docs/arquitetura/diagramas/`.
- ADR-002, ADR-003 e ADR-004, sobre tecnologias, quizzes e simulados, e tentativas.
- Memória do projeto para agentes de IA, em `AI_MEMORY/`.
- Registro de desenvolvimento, com LOG-001 e LOG-002.

### Modificado

- Dificuldade em cinco níveis, no lugar de três.
- Histórico no horário local, com os tipos de erro.
- Índice de `docs/`, que passa a separar o planejamento do levantamento do código existente.
- Este arquivo, que deixa de ser um modelo em branco.

### Corrigido

- Questão e alternativas são gravadas juntas; uma falha não deixa mais cadastro incompleto.
- Uma questão não pode mais ter duas alternativas corretas.
- Só tentativas incorretas podem ser classificadas.
- Mensagem clara ao tentar excluir uma questão em uso.

---

# Referências

- Repositório: https://github.com/pedroh288/QuestVault
- Documentação: [docs/README.md](docs/README.md)
- Registro de desenvolvimento: [docs/DEVELOPMENT_LOG.md](docs/DEVELOPMENT_LOG.md)
- Política de versionamento: [SemVer](https://semver.org/lang/pt-BR/)

---

**Documento:** Histórico de Alterações  
**Versão do modelo:** 2.0.0
