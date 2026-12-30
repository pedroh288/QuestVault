# Referência dos Módulos

## `database.connection`

| Função | Retorno | Descrição |
| --- | --- | --- |
| `conectar()` | `sqlite3.Connection` | Cria `data/` e abre uma conexão com chaves estrangeiras ativas. |
| `inicializar_banco()` | `None` | Executa `schema.sql` e fecha a conexão. |

## `database.materias`

| Função | Retorno | Validação/comportamento |
| --- | --- | --- |
| `cadastrar_materia(nome)` | ID inteiro | Remove espaços; rejeita vazio e nome duplicado. |
| `listar_materias()` | lista de `(id, nome)` | Ordena por nome. |

## `database.conteudos`

| Função | Retorno | Validação/comportamento |
| --- | --- | --- |
| `cadastrar_conteudo(materia_id, nome)` | ID inteiro | Rejeita vazio, disciplina inexistente e repetição na mesma disciplina. |
| `listar_conteudos(materia_id)` | lista de `(id, nome)` | Filtra por disciplina e ordena por nome. |
| `listar_todos_conteudos()` | lista de `(id, nome_conteudo, nome_materia)` | Usa `INNER JOIN`; ordena por matéria e conteúdo. |

## `database.questoes`

| Função | Retorno | Validação/comportamento |
| --- | --- | --- |
| `cadastrar_questao(...)` | ID inteiro | Enunciado obrigatório; dificuldade 1–3; tipos permitidos; ano positivo quando informado; conteúdo deve existir. |
| `buscar_questao(questao_id)` | tupla completa ou `None` | Consulta por chave. |
| `listar_questoes()` | lista de tuplas | Inclui nomes de conteúdo e matéria via `INNER JOIN`. |
| `listar_questoes_por_conteudo(conteudo_id)` | lista de `(id, enunciado, dificuldade, tipo)` | Filtra por conteúdo. |
| `excluir_questao(questao_id)` | booleano | Informa se alguma linha foi removida; pode falhar se houver referências sem cascata. |

Argumentos opcionais no cadastro: `fonte`, `prova`, `ano`, `especificacao` e `resolucao`.

## `database.alternativas`

| Função | Retorno | Validação/comportamento |
| --- | --- | --- |
| `cadastrar_alternativa(questao_id, letra, texto, correta=False)` | ID inteiro | Normaliza letra em maiúscula; rejeita letra/texto vazios, `correta` não booleano, questão inexistente e letra repetida. |
| `listar_alternativas(questao_id)` | lista de `(id, letra, texto, correta)` | Ordena pela letra. |
| `buscar_alternativa_correta(questao_id)` | `(id, letra, texto)` ou `None` | Busca `correta = 1`. |
| `excluir_alternativas(questao_id)` | inteiro | Quantidade de alternativas removidas. |

## `database.tentativas`

| Função | Retorno | Validação/comportamento |
| --- | --- | --- |
| `registrar_tentativa(questao_id, resposta, acertou, observacao=None)` | ID inteiro | `acertou` precisa ser booleano; remove espaços da resposta, se informada. |
| `buscar_tentativa(tentativa_id)` | tupla completa ou `None` | Consulta por chave. |
| `listar_tentativas_por_questao(questao_id)` | lista de tuplas | Histórico em ordem decrescente de resposta. |
| `listar_todas_tentativas()` | lista de tuplas | Inclui enunciado da questão. |
| `calcular_desempenho()` | dicionário | Retorna `total`, `acertos`, `erros` e `aproveitamento` (0–100, duas casas). |

## `database.tentativa_erros`

| Função | Retorno | Validação/comportamento |
| --- | --- | --- |
| `registrar_erros(tentativa_id, categorias)` | inteiro | Retorna 0 para coleção vazia; remove repetidas; aceita apenas as sete categorias permitidas. |
| `listar_erros_por_tentativa(tentativa_id)` | lista de strings | Ordena alfabeticamente. |
| `listar_todos_erros()` | lista de `(tentativa_id, categoria)` | Ordena por tentativa. |

## `utils`

`utils/colors.py` contém constantes ANSI para estilos e cores no terminal, mas nenhuma parte do núcleo as utiliza atualmente. `utils/utils.py` está vazio.
