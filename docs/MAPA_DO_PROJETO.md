# Mapa do Projeto QuestVault

> **Retrato histórico de 2026-11-30**, anterior à interface, aos serviços e à versão 1 do banco. Para a situação atual, veja o [estado do projeto](../AI_MEMORY/00_CONTEXT/CURRENT_STATE.md).

## Objetivo

O QuestVault é um projeto Python para montar um acervo de questões de estudo e acompanhar a prática. Seu modelo atual organiza questões por disciplina e conteúdo, armazena alternativas e resoluções, registra cada tentativa de resposta e classifica os motivos dos erros. O esquema também prevê simulados, embora sua camada Python ainda não exista.

## Estado atual

O núcleo implementado é uma camada de persistência em SQLite. Não há interface de linha de comando, interface gráfica, API web, autenticação ou regra de negócio de simulados implementada. `main.py` está vazio; portanto, ainda não há ponto de entrada utilizável da aplicação.

No banco local encontrado durante o levantamento havia 1 disciplina, 3 conteúdos, 2 questões, 4 alternativas, 2 tentativas e 4 classificações de erro. Esses dados são de demonstração/local e não fazem parte do código versionado.

## Estrutura real

```text
questvault/
├── main.py                         # reservado para o ponto de entrada; vazio
├── README.md                       # presente, porém vazio
├── .gitignore
├── database/
│   ├── connection.py               # conexão e inicialização SQLite
│   ├── schema.sql                  # DDL, restrições e índices
│   ├── materias.py                 # disciplinas
│   ├── conteudos.py                # conteúdos vinculados a disciplinas
│   ├── questoes.py                 # questões vinculadas a conteúdos
│   ├── alternativas.py             # alternativas de questões
│   ├── tentativas.py               # respostas e desempenho
│   └── tentativa_erros.py          # causas de erro por tentativa
├── utils/
│   ├── __init__.py
│   ├── colors.py                   # utilitários de cor ANSI ainda não integrados
│   └── utils.py                    # vazio
├── test/                           # scripts de demonstração manual, ignorados pelo Git
├── data/questvault.db              # banco SQLite local, ignorado pelo Git
├── log/progresso1.txt              # registro de contexto/commits, ignorado pelo Git
├── notes.md                        # estrutura planejada inicial, ignorada pelo Git
└── style.txt                       # vazio, ignorado pelo Git
```

## Fluxo de dados principal

```mermaid
flowchart TD
    A[Disciplina] --> B[Conteúdo]
    B --> C[Questão]
    C --> D[Alternativas]
    C --> E[Tentativa]
    E --> F[Motivos de erro]
    C -. planejamento .-> G[Simulado]
```

1. A aplicação inicializa o banco com `database.connection.inicializar_banco()`.
2. Cadastra uma disciplina e seus conteúdos.
3. Cadastra questões vinculadas a um conteúdo, opcionalmente com alternativas e resolução.
4. Ao responder, registra uma tentativa, com resposta, acerto/erro e observação.
5. Uma tentativa pode receber várias categorias de erro; o desempenho global é calculado das tentativas.

## Fonte de verdade por assunto

| Assunto | Fonte principal |
| --- | --- |
| Estrutura do banco | `database/schema.sql` |
| Caminho do banco e inicialização | `database/connection.py` |
| Operações de persistência | módulos `database/*.py` |
| Exemplos executáveis | `test/teste_*.py` |
| Histórico de evolução | histórico Git e `log/progresso1.txt` |
| Documentação técnica | `docs/` |

## Histórico resumido

O histórico local registra uma implementação incremental da camada de dados em 1º de novembro de 2026: esquema, conexão, disciplinas, conteúdos, questões, alternativas, tentativas e categorias de erro. O último commit ajusta o `.gitignore` para não versionar testes e logs. A convenção registrada no log é Conventional Commits em português, usando Commitizen (`cz c`).

## Divergências entre plano e código

`notes.md` descreve uma estrutura futura com `models/`, `services/`, `imports/`, `exports/` e `requirements.txt`. Nenhum desses componentes existe no diretório atual. A estrutura deste mapa representa o estado real, não o plano inicial.
