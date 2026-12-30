# Desenvolvimento

## Requisitos

- Python 3; o projeto foi testado com a versão 3.13.
- Nenhuma dependência externa.

## Executar

Na raiz do repositório:

```bash
python main.py
```

## Testar

```bash
python -m unittest
```

Os testes ficam em `tests/` e usam bancos temporários; o banco real não é aberto.

Os scripts de `test/`, ignorados pelo Git, são demonstrações antigas. Eles **gravam no banco real**: não os execute sem uma cópia de `data/questvault.db`.

## Convenções

Commits, nomes e versões seguem [CONVENTIONS.md](../AI_MEMORY/00_CONTEXT/CONVENTIONS.md).

## O que versionar

Código, testes, esquema e documentação. O banco em `data/`, `.venv/`, caches, logs e `test/` são ignorados.
