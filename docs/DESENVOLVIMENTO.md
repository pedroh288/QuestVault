# Desenvolvimento

## Requisitos

- Python 3; o projeto foi testado com a versão 3.13.
- Textual 8, na versão indicada em `requirements.txt`.

```bash
python -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

## Executar

Na raiz do repositório:

```bash
python main.py
```

## Testar

```bash
.venv/bin/python -m unittest
```

Os testes ficam em `tests/` e usam bancos temporários; o banco real não é aberto. Os de interface abrem a janela em um terminal simulado e são os mais demorados.

Os scripts de `test/`, ignorados pelo Git, são demonstrações antigas. Eles **gravam no banco real**: não os execute sem uma cópia de `data/questvault.db`.

## Convenções

Commits, nomes e versões seguem [CONVENTIONS.md](../AI_MEMORY/00_CONTEXT/CONVENTIONS.md).

## Versões

O projeto segue o [Versionamento Semântico](https://semver.org/lang/pt-BR/). A primeira versão, 0.1.0, é a primeira que funcionou e atendeu ao escopo inicial.

| Mudança | Parte que aumenta | Exemplo |
| --- | --- | --- |
| Correção de bug | PATCH | 0.2.0 → 0.2.1 |
| Funcionalidade nova ou mudança na estrutura visual | MINOR | 0.2.1 → 0.3.0 |
| Mudança incompatível, antes da 1.0.0 | MINOR | 0.3.0 → 0.4.0 |
| Mudança incompatível, a partir da 1.0.0 | MAJOR | 1.4.2 → 2.0.0 |

Mudanças só em documentação ou testes não geram versão. A passagem para a 1.0.0, que declara o sistema estável, é decisão do responsável.

Para criar uma versão:

1. Atualize `__version__` em `main.py`, a versão no `README.md` e o `CHANGELOG.md`, passando os itens de "Não lançado" para a nova versão.
2. Execute os testes; um deles compara o programa com o changelog.
3. Faça o commit e crie nele a tag anotada: `git tag -a v0.3.0 -m "v0.3.0 — resumo da mudança"`.

Uma tag criada não é movida nem reutilizada.

## O que versionar

Código, testes, esquema e documentação. O banco em `data/`, `.venv/`, caches, logs e `test/` são ignorados.
