> **Objetivo:** Registrar as mudanças relevantes realizadas em cada versão do projeto, permitindo acompanhar sua evolução de maneira clara, organizada e rastreável.

**Projeto:** QuestVault  
**Repositório:** https://github.com/pedroh288/QuestVault  
**Formato de versionamento:** Versionamento Semântico ([SemVer](https://semver.org/lang/pt-BR/))  
**Idioma:** Português Brasileiro

---

## [Não lançado]

> Alterações realizadas, mas ainda não publicadas em uma versão oficial.

### Adicionado

- Interface de terminal, aberta por `python main.py`, com conversa rolável, opções por número, setas ou mouse, e atalhos no rodapé.
- Dependência do Textual, em `requirements.txt`.
- Cadastro completo de questões, com alternativas, filtros, edição e exclusão.
- Resolução com correção automática e classificação dos erros, na hora ou depois.
- Quizzes, com correção a cada questão, e simulados, com correção no final; os dois podem ser interrompidos e retomados.
- Migração do banco, com cópia de segurança.
- Testes automatizados, em `tests/`, e README principal.
- Visão geral, requisitos, regras de negócio, especificação dos casos de uso, glossário, matriz de rastreabilidade e decisões pendentes, em `docs/requisitos/`.
- Modelo de dados e arquitetura planejada, em `docs/arquitetura/`.
- Diagramas UML de casos de uso, classes, sequência, atividades e estados, em PlantUML e SVG, em `docs/arquitetura/diagramas/`.
- ADR-002 a ADR-005, sobre tecnologias, quizzes e simulados, tentativas e interface.
- Memória do projeto para agentes de IA, em `AI_MEMORY/`.
- Registro de desenvolvimento, com LOG-001 a LOG-003.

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
