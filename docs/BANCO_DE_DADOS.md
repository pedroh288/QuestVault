# Banco de Dados

## Inicialização e localização

`database.connection` determina a raiz a partir de sua própria localização, cria `data/` se necessário e usa o arquivo `data/questvault.db`. `inicializar_banco()` lê `database/schema.sql` e executa seu conteúdo com `executescript`.

Toda conexão ativa `PRAGMA foreign_keys = ON`. Isso é importante porque o SQLite deixa a fiscalização de chaves estrangeiras desativada por padrão em novas conexões.

## Modelo relacional

```mermaid
erDiagram
    MATERIAS ||--o{ CONTEUDOS : possui
    CONTEUDOS ||--o{ QUESTOES : classifica
    QUESTOES ||--o{ ALTERNATIVAS : oferece
    QUESTOES ||--o{ TENTATIVAS : recebe
    TENTATIVAS ||--o{ TENTATIVA_ERROS : classifica
    SIMULADOS ||--o{ SIMULADO_QUESTOES : contem
    QUESTOES ||--o{ SIMULADO_QUESTOES : participa
```

## Tabelas

| Tabela | Finalidade | Regras importantes |
| --- | --- | --- |
| `materias` | Disciplinas, como Matemática. | `nome` obrigatório e único. |
| `conteudos` | Assuntos dentro de uma disciplina. | FK para `materias`; par `(materia_id, nome)` único. |
| `questoes` | Enunciado, metadados e resolução. | FK para `conteudos`; dificuldade somente 1, 2 ou 3; tipo `multipla_escolha` ou `verdadeiro_falso`. |
| `alternativas` | Opções de resposta. | FK para `questoes` com cascata; letra única por questão; `correta` é 0 ou 1. |
| `tentativas` | Respostas já dadas. | FK para `questoes`; `acertou` é 0 ou 1; data automática. |
| `tentativa_erros` | Categorias que explicam um erro. | FK para `tentativas` com cascata; categoria restrita; sem repetição por tentativa. |
| `simulados` | Metadados de um treino ou simulado. | modo `treino` ou `simulado`; finalização opcional. |
| `simulado_questoes` | Associação ordenada entre simulados e questões. | FKs; uma questão e uma posição não se repetem no mesmo simulado. |

## Campos da questão

Além de `conteudo_id`, `enunciado`, `dificuldade` e `tipo`, a tabela `questoes` permite registrar `fonte`, `prova`, `ano`, `especificacao`, `resolucao` e `criada_em`.

## Categorias de erro aceitas

`conceito`, `formula`, `calculo`, `interpretacao`, `atencao`, `estrategia` e `chute`.

## Índices

O esquema tem índices sobre as chaves de navegação usadas nas consultas: conteúdo por matéria, questão por conteúdo, alternativa por questão, tentativa por questão, erro por tentativa e questões por simulado.

## Cuidados de integridade

- O banco não impõe que uma questão de múltipla escolha tenha exatamente uma alternativa correta. A regra precisa ser implementada no fluxo de cadastro, caso seja necessária.
- `tentativas.questao_id` não tem `ON DELETE CASCADE`; por isso, uma questão com tentativa associada não deve ser removida sem uma decisão explícita de retenção ou exclusão do histórico.
- A função `registrar_erros()` elimina categorias repetidas antes do insert, mas não traduz um `tentativa_id` inexistente para uma mensagem de domínio: o SQLite levantará `IntegrityError`.
