# Arquitetura

## Visão geral

O QuestVault usa uma arquitetura simples de acesso a dados:

```mermaid
flowchart LR
    U[Script, CLI ou interface futura] --> R[Módulos de domínio/persistência\ndatabase/*.py]
    R --> C[database.connection]
    C --> S[(SQLite\ndata/questvault.db)]
    I[database/schema.sql] --> C
```

Os módulos em `database/` funcionam como repositórios: recebem dados, fazem validações locais, executam SQL parametrizado e devolvem IDs, tuplas ou dicionários. Cada operação abre e fecha sua própria conexão.

## Componentes

| Componente | Responsabilidade | Dependências |
| --- | --- | --- |
| `connection.py` | Localiza o projeto, cria `data/`, abre conexão e aplica o esquema. | `pathlib`, `sqlite3`, `schema.sql` |
| `schema.sql` | Define tabelas, chaves, validações e índices. | SQLite |
| `materias.py` | Cadastra e lista disciplinas. | `connection.conectar` |
| `conteudos.py` | Cadastra e lista conteúdos por disciplina ou globalmente. | `connection.conectar` |
| `questoes.py` | Cadastra, consulta, lista e exclui questões. | `connection.conectar` |
| `alternativas.py` | Cadastra, consulta e exclui alternativas. | `connection.conectar` |
| `tentativas.py` | Registra histórico e calcula desempenho. | `connection.conectar` |
| `tentativa_erros.py` | Associa categorias de erro a uma tentativa. | `connection.conectar` |
| `utils/colors.py` | Expõe códigos ANSI para uma futura UI de terminal. | nenhum módulo interno |

## Decisões atuais

- **SQLite local:** não há servidor nem configuração externa; o banco fica em `data/questvault.db`.
- **Integridade no banco e no Python:** o esquema usa `NOT NULL`, `UNIQUE`, `CHECK` e chaves estrangeiras; os módulos antecipam algumas mensagens de erro mais claras.
- **SQL parametrizado:** os valores são passados com `?`, evitando montagem manual de SQL.
- **Conexões curtas:** cada função abre uma conexão, executa, faz `commit` quando altera dados e fecha no `finally`.
- **Retornos simples:** inserções retornam `lastrowid`; consultas retornam tuplas do `sqlite3`; `calcular_desempenho()` retorna um dicionário.

## Limites e consequências

- As funções de cada módulo têm acoplamento direto ao SQLite e não usam interfaces, modelos ou serviços; isso é adequado para o estágio inicial, mas dificulta trocar a fonte de dados ou adicionar regras mais complexas.
- Há tabelas de simulados no esquema, mas não há módulo que as manipule.
- Não existe uma camada que coordene a criação de questão com suas alternativas como operação única. Se uma etapa falhar, o chamador precisa lidar com o estado parcial.
- O uso de `ON DELETE CASCADE` existe em `alternativas`, `tentativa_erros` e `simulado_questoes`; não existe cascata de questão para tentativas. Assim, excluir uma questão que tenha tentativas pode ser recusado por integridade referencial.
- `utils/colors.py` não é importado pelo núcleo atual.
