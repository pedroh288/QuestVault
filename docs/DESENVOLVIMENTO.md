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

## O que versionar

Código, testes, esquema e documentação. O banco em `data/`, `.venv/`, caches, logs e `test/` são ignorados.
