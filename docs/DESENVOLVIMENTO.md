# Desenvolvimento

## Requisitos atuais

- Python 3.13 foi usado no ambiente encontrado.
- O projeto usa apenas a biblioteca padrão: `sqlite3` e `pathlib` no núcleo.
- Não há `requirements.txt`, `pyproject.toml` ou gerenciador de dependências no diretório atual.

## Inicializar o banco

Na raiz do repositório:

```bash
python -c "from database.connection import inicializar_banco; inicializar_banco()"
```

O comando cria `data/questvault.db`, se necessário, e aplica as tabelas e índices definidos em `database/schema.sql`.

## Scripts de demonstração

Os arquivos em `test/` são scripts executáveis, não testes automatizados em `pytest` ou `unittest`:

```bash
python test/teste_banco.py
python test/teste_materias.py
python test/teste_conteudo.py
python test/teste_questoes.py
python test/teste_alternativas.py
python test/teste_tentativas.py
```

Eles compartilham o mesmo banco local e podem inserir dados. Execute-os na ordem mostrada; alguns pressupõem a disciplina, o conteúdo ou uma questão já existentes. Para experimentar sem alterar dados importantes, faça uma cópia do arquivo `data/questvault.db` antes.

## Verificação realizada no levantamento

Foi executado `python -m compileall -q main.py database utils test` com Python 3.13.12 e a compilação terminou sem erros de sintaxe. Isso não substitui testes de comportamento.

## Convenções registradas

- O histórico e `log/progresso1.txt` usam Conventional Commits em português.
- O fluxo indicado no log usa Commitizen: `cz c`.
- O `.gitignore` exclui ambiente virtual, banco local, testes, logs, anotações pessoais e cache Python.

## O que versionar

Devem ser versionados código, esquema, documentação e configurações do projeto. O banco local em `data/`, `.venv/`, caches, logs e os scripts atuais de `test/` estão ignorados pelo Git. Se os testes passarem a ser parte oficial do produto, o `.gitignore` deverá ser revisto.
