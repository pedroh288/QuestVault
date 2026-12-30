# Arquitetura

Como o código está organizado. As razões e as regras estão na [Arquitetura planejada](arquitetura/ARQUITETURA_PLANEJADA.md).

```mermaid
flowchart LR
    M[main.py] --> I[interface/]
    I --> S[services/]
    I -. consultas simples .-> D[database/]
    S --> D
    D --> B[(data/questvault.db)]
    I --> U[utils/colors.py]
```

## Componentes

| Componente | Responsabilidade |
| --- | --- |
| `main.py` | Prepara o banco e abre o menu principal. |
| `interface/entrada.py` | Leitura, mensagens, cores e menus. |
| `interface/acervo.py` | Telas de matérias, conteúdos e questões. |
| `interface/estudo.py` | Telas de resolução, quizzes, simulados, histórico e desempenho. |
| `services/questoes.py` | Cadastro completo, edição e exclusão de questões. |
| `services/resolucao.py` | Correção, registro da tentativa e classificação do erro. |
| `services/simulados.py` | Seleção, realização, finalização e resultado. |
| `database/` | SQL, conexão, esquema e migração. |

## Decisões de implementação

- **Só biblioteca padrão:** nada precisa ser instalado.
- **SQL parametrizado:** os valores nunca são montados no texto do SQL.
- **Transações:** cada função de `database/` abre a própria conexão ou recebe uma, pelo parâmetro `conexao`. Com isso, um serviço agrupa várias gravações em uma só transação.
- **Registros por nome:** as consultas devolvem `sqlite3.Row`, que aceita `registro["nome"]` e também posição.
- **Erros:** um problema que o usuário pode corrigir é um `ValueError` com mensagem em português; a interface o mostra e continua.
- **Cores:** só aparecem em terminal e são desligadas pela variável `NO_COLOR`.
