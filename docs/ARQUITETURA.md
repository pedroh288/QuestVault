# Arquitetura

Como o código está organizado. As razões e as regras estão na [Arquitetura planejada](arquitetura/ARQUITETURA_PLANEJADA.md).

```mermaid
flowchart LR
    M[main.py] --> I[interface/]
    I --> S[services/]
    I -. consultas simples .-> D[database/]
    S --> D
    D --> B[(data/questvault.db)]
    I --> T[Textual]
```

## Componentes

| Componente | Responsabilidade |
| --- | --- |
| `main.py` | Localiza o Textual, prepara o banco e abre o menu principal. |
| `interface/janela.py` | Janela: conversa, painel de opções, campo de entrada e atalhos. |
| `interface/entrada.py` | Leitura, mensagens e menus usados pelas telas. |
| `interface/comandos.py` | Comandos com barra: `/ajuda`, `/status` e `/versão`. |
| `interface/acervo.py` | Telas de matérias, conteúdos e questões. |
| `interface/estudo.py` | Telas de resolução, quizzes, simulados, histórico e desempenho. |
| `services/questoes.py` | Cadastro completo, edição e exclusão de questões. |
| `services/resolucao.py` | Correção, registro da tentativa e classificação do erro. |
| `services/simulados.py` | Seleção, realização, finalização e resultado. |
| `database/` | SQL, conexão, esquema e migração. |

## Decisões de implementação

- **Uma dependência:** o Textual, só em `interface/` ([ADR-005](decisoes/ADR-005-textual-na-interface.md)). O restante usa a biblioteca padrão.
- **Telas assíncronas:** cada tela é uma função que espera a resposta com `await`, enquanto a janela continua ativa.
- **Comandos com barra:** a janela os trata antes de entregar a resposta à tela, por isso a pergunta atual continua esperando. Para criar um, acrescente-o à lista em `criar_comandos`; a ajuda é montada a partir dela.
- **SQL parametrizado:** os valores nunca são montados no texto do SQL.
- **Transações:** cada função de `database/` abre a própria conexão ou recebe uma, pelo parâmetro `conexao`. Com isso, um serviço agrupa várias gravações em uma só transação.
- **Registros por nome:** as consultas devolvem `sqlite3.Row`, que aceita `registro["nome"]` e também posição.
- **Erros:** um problema que o usuário pode corrigir é um `ValueError` com mensagem em português; a interface o mostra em uma notificação e continua.
- **Texto do usuário:** é mostrado como foi escrito; colchetes não viram formatação. Ao colar várias linhas, elas são unidas em uma.
