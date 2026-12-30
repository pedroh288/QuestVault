> **Objetivo:** Manter um histórico cronológico, técnico, rastreável e reproduzível das atividades realizadas durante o ciclo de vida do projeto.
> 
> **Padrão:** Registro Técnico de Engenharia  
> **Idioma:** Português Brasileiro  
> **Fuso horário:** UTC-03:00 (Brasília)  
> **Política de atualização:** Histórico incremental. Novos registros devem ser adicionados no início da seção de desenvolvimento.

---

# 1. Informações do Projeto

| Campo | Descrição |
|---|---|
| Nome do projeto | QuestVault |
| Repositório | https://github.com/pedroh288/QuestVault |
| Tipo de projeto | Software |
| Estado do desenvolvimento | Desenvolvimento |
| Data de criação do registro | 2026-12-29 |
| Última atualização | 2026-12-30 |
| Responsável | @pedroh288 |
| Branch principal | master |

## 1.1 Ambiente Técnico

- **Sistema operacional:** Linux.
- **Linguagem:** Python 3.13 no ambiente local.
- **Banco de dados:** SQLite, em arquivo local.
- **Hardware e implantação:** não se aplicam; o projeto é um software local.

---
# 2. Histórico de Desenvolvimento

> Adicione novos registros no início desta seção. Não sobrescreva silenciosamente registros anteriores. O modelo completo de registro está no repositório `TEMPLATES`, em `docs/DEVELOPMENT_LOG.md`.

---

## LOG-004 — Comandos com barra

| Metadado | Informação |
|---|---|
| Identificador | LOG-004 |
| Data | 2026-12-30 |
| Responsável | Claude Code, a pedido de @pedroh288 |
| Categoria | Desenvolvimento |
| Estado | Concluído; aguarda revisão humana |
| Commit relacionado | Commits de 2026-12-30 posteriores a `407e32b` |
| Issue relacionada | Nenhuma |

### 1. Objetivo

Aceitar `/ajuda`, `/status` e `/versão` e reunir sugestões de novos comandos.

### 2. Atividades Realizadas

| Arquivo / Componente | Operação | Descrição |
|---|---|---|
| `interface/comandos.py` | Criado | Os três comandos |
| `interface/janela.py`, `main.py` | Modificado | Tratamento da barra e versão 0.3.0 |
| `tests/test_interface.py` | Modificado | 4 testes novos |
| `docs/sugestões_IA.md` | Criado | Sugestões, ainda não aprovadas |

### 3. Testes e Validação

| Teste | Resultado obtido | Estado |
|---|---|---|
| Testes automatizados | 41 aprovados | APROVADO |
| Os três comandos em um pseudoterminal, com banco vazio | Funcionaram | APROVADO |

---

**Fim do registro — LOG-004**

---

## LOG-003 — Nova interface de terminal

| Metadado | Informação |
|---|---|
| Identificador | LOG-003 |
| Data | 2026-12-30 |
| Responsável | Claude Code, a pedido de @pedroh288 |
| Categoria | Desenvolvimento |
| Estado | Concluído; aguarda revisão humana |
| Commit relacionado | Commits de 2026-12-30 posteriores a `d3caff3` |
| Issue relacionada | Nenhuma |

### 1. Objetivo

Melhorar a interface de terminal, sem mudar funcionalidades.

### 2. Atividades Realizadas

| Arquivo / Componente | Operação | Descrição |
|---|---|---|
| `interface/janela.py` | Criado | Janela com conversa, painel de opções, campo de entrada e atalhos |
| `interface/`, `main.py` | Modificado | Telas assíncronas, sem `input` nem `print` |
| `requirements.txt` | Criado | Textual, autorizado pelo responsável (ADR-005) |
| `tests/test_interface.py` | Modificado | Testes no terminal simulado e 6 novos |
| `main.py`, `tests/test_versao.py`, `CHANGELOG.md` | Modificado | Versionamento semântico, com as versões 0.1.0 (`d3caff3`) e 0.2.0 |

`services/`, `database/` e os dados não foram alterados.

### 3. Testes e Validação

| Teste | Resultado obtido | Estado |
|---|---|---|
| Testes automatizados | 37 aprovados | APROVADO |
| Abrir, navegar e sair em um pseudoterminal, com banco vazio | Funcionou, também sem ativar o `.venv` | APROVADO |
| Uso com questões reais | — | NÃO EXECUTADO |

---

**Fim do registro — LOG-003**

---

## LOG-002 — Implementação do escopo inicial

| Metadado | Informação |
|---|---|
| Identificador | LOG-002 |
| Data | 2026-12-29 |
| Responsável | Claude Code, a pedido de @pedroh288 |
| Categoria | Desenvolvimento |
| Estado | Concluído; aguarda revisão humana |
| Commit relacionado | Commits de 2026-12-29 posteriores a `2b6c71d` |
| Issue relacionada | Nenhuma |

### 1. Objetivo

Tornar o escopo inicial utilizável no terminal.

### 2. Contexto

Só existia a persistência inicial, com divergências em relação ao plano. O responsável resolveu DP-01, DP-02, DP-03 e DP-05.

### 3. Atividades Realizadas

| Arquivo / Componente | Operação | Descrição |
|---|---|---|
| `database/` | Modificado | Esquema na versão 1, migração, transações compartilhadas, filtros e módulo de simulados |
| `services/`, `interface/`, `main.py` | Criado | Regras, telas e ponto de entrada |
| `tests/` | Criado | 30 testes com `unittest` |
| `utils/` | Versionado | Arquivos do responsável, sem alteração; as cores passaram a ser usadas |
| `data/questvault.db` | Modificado | Excluídas 2 questões e 2 tentativas de teste, a pedido; banco migrado |
| `README.md`, `docs/`, `AI_MEMORY/` | Modificado | Situação atual |

### 4. Implementação Técnica

Detalhes em [ARQUITETURA.md](ARQUITETURA.md) e [BANCO_DE_DADOS.md](BANCO_DE_DADOS.md).

### 5. Problemas e Diagnóstico

| Problema identificado | Solução aplicada | Estado |
|---|---|---|
| O histórico revelaria o resultado de um simulado aberto | Respostas de simulado aberto ficam fora do histórico e do desempenho | Resolvido |
| Mudar o limite da dificuldade exige recriar a tabela | Migração só para bancos sem questões, com cópia | Resolvido |

### 6. Testes e Validação

| Teste | Resultado obtido | Estado |
|---|---|---|
| `python -m unittest` | 30 testes aprovados | APROVADO |
| Integridade do banco real após a migração | Sem erros; 1 matéria e 3 conteúdos mantidos | APROVADO |
| Navegação no terminal com o banco real | Menus e consultas funcionaram | APROVADO |
| Uso com questões reais | — | NÃO EXECUTADO |

### 7. Resultados e Próximas Atividades

Faltam a revisão do responsável e as decisões DP-04, DP-06, DP-08 e DP-12, que têm comportamento provisório. As cópias `questvault-antes-da-limpeza.db` e `questvault-antes-da-v1.db`, em `data/`, podem ser apagadas pelo responsável quando não forem mais úteis.

---

**Fim do registro — LOG-002**

---

## LOG-001 — Documentação de planejamento

| Metadado | Informação |
|---|---|
| Identificador | LOG-001 |
| Data | 2026-12-29 |
| Responsável | Claude Code, a pedido de @pedroh288 |
| Categoria | Documentação |
| Estado | Concluído; aguarda revisão humana |
| Commit relacionado | Commits `docs` de 2026-12-29, posteriores a `61cf3ac` |
| Issue relacionada | Nenhuma |

### 1. Objetivo

Criar uma base documental suficiente para orientar o desenvolvimento futuro, sem implementar o sistema.

### 2. Contexto

O repositório tinha a persistência inicial em `database/`, um levantamento desse código em `docs/` e modelos em branco em `AI_MEMORY/`, `docs/` e `CHANGELOG.md`.

### 3. Atividades Realizadas

| Arquivo / Componente | Operação | Descrição |
|---|---|---|
| `docs/requisitos/` | Criado | Escopo, requisitos, regras, casos de uso, glossário, rastreabilidade e pendências |
| `docs/arquitetura/` | Criado | Modelo de dados, arquitetura planejada e 15 diagramas |
| `docs/decisoes/` | Criado | ADR-002, ADR-003 e ADR-004 |
| `docs/README.md` | Modificado | Índice do planejamento; o levantamento anterior foi mantido |
| `docs/DEVELOPMENT_LOG.md`, `CHANGELOG.md` | Modificado | Modelos em branco preenchidos |
| `AI_MEMORY/` | Modificado | Contexto, fluxo de trabalho, índices, regras para agentes e SESSION-001 |

### 4. Implementação Técnica

Os diagramas foram escritos em PlantUML e exportados com a versão 1.2025.4, executada fora do repositório. O comando está em [diagramas/README.md](arquitetura/diagramas/README.md).

### 5. Problemas e Diagnóstico

| Problema identificado | Solução aplicada | Estado |
|---|---|---|
| O código existente diverge do plano, como na dificuldade de 1 a 3 | Registrado, sem alterar o código | Pendente (DP-01) |
| Tentativas não se ligam a simulados | ADR-004 proposto | Pendente (DP-03) |
| `TEMPLATES` não tem modelo para requisitos nem diagramas | Normas gerais e estrutura do DEKU_IA usadas como referência | Resolvido |

### 6. Testes e Validação

| Teste | Resultado obtido | Estado |
|---|---|---|
| Geração dos 15 diagramas | Sem erros; imagens conferidas visualmente | APROVADO |
| Links relativos e âncoras | Nenhum destino inexistente | APROVADO |
| Identificadores citados e definidos | Nenhuma referência sem definição | APROVADO |
| Arquivos fora do escopo | Conteúdo idêntico ao inicial, por SHA-256 | APROVADO |
| Testes de software | Não se aplicam a esta atividade | NÃO EXECUTADO |

### 7. Resultados e Próximas Atividades

A documentação cobre o escopo inicial. O início do desenvolvimento depende da revisão humana e das decisões DP-01, DP-02, DP-03 e DP-05.

---

**Fim do registro — LOG-001**

---

# 3. Regras de Manutenção do Registro
1. Toda atividade relevante de desenvolvimento deve possuir um registro correspondente ao final do dia de desenvolvimento do projeto;
2. _Commits_ são diferentes dos registros de LOG: enquanto o _commit_ registra pequenas alterações e tarefas pontuais (ex.: `commit 1`: correção de bug; `commit 2`: adição de nova _feature_; `commit 3`: adição de documentação), o registro de LOG apresenta o resumo detalhado de tudo o que foi feito no dia (ex.: _push_ dos _commits_ 1, 2 e 3, com os arquivos X, Y e Z editados e os arquivos A, B e C criados, entre outros);
3. Os registros devem ser organizados cronologicamente, com o mais recente primeiro;
4. Utilize identificadores únicos e sequenciais: LOG-001, LOG-002, LOG-003;
5. Registre atividades efetivamente realizadas, não apenas planejadas;
6. Diferencie resultados comprovados de hipóteses e suposições;
7. Registre experimentos malsucedidos quando apresentarem valor técnico;
8. Referencie commits, issues e evidências sempre que possível;
9. Nunca inclua senhas, chaves de API, tokens ou credenciais;
10. Mantenha os registros objetivos, técnicos e reproduzíveis;
11. Atualize a documentação durante o desenvolvimento, não apenas ao final do projeto.

---

**Documento:** Registro de Desenvolvimento de Engenharia  
**Versão do modelo:** 2.0.1
**Formato:** Markdown  