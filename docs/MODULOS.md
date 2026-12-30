# Referência dos Módulos

As funções de `database/` aceitam o parâmetro opcional `conexao`, para participar de uma transação já aberta. Dados inválidos geram `ValueError` com mensagem em português.

## `services.questoes`

| Função | Retorno | Comportamento |
| --- | --- | --- |
| `montar_alternativas(tipo, textos, correta)` | lista de `(letra, texto, correta)` | Atribui as letras e valida a correta. |
| `cadastrar(conteudo_id, enunciado, dificuldade, tipo, textos, correta, **opcionais)` | ID | Grava questão e alternativas juntas. |
| `obter(questao_id)` | `(questao, alternativas)` | Erro se não existir. |
| `editar(questao_id, enunciado, dificuldade, resolucao)` | — | Recusa questão em uso. |
| `excluir(questao_id)` | — | Recusa questão em uso. |

## `services.resolucao`

| Função | Retorno | Comportamento |
| --- | --- | --- |
| `responder(questao_id, resposta, simulado_questao_id=None)` | dicionário com `tentativa_id`, `acertou`, `gabarito` e `resolucao` | Corrige e registra. |
| `classificar(tentativa_id, categorias, observacao=None)` | — | Só tentativas incorretas; acrescenta às categorias já registradas. |

## `services.simulados`

| Função | Retorno | Comportamento |
| --- | --- | --- |
| `selecionar(quantidade, materia_id, conteudo_id, dificuldade)` | lista de questões | Sorteio sem repetição, só com gabarito; pode vir menos que o pedido. |
| `criar(nome, modo, questoes_ids)` | ID | Modo `treino` (quiz) ou `simulado`. |
| `pendentes(simulado_id)` | lista | Questões sem resposta, em ordem. |
| `responder(simulado_id, item, resposta)` | correção ou `None` | No simulado, não devolve o resultado. |
| `finalizar(simulado_id)` | — | No simulado, registra o que falta em branco. |
| `resultado(simulado_id)` | dicionário | Só depois da finalização. |

## `database`

| Módulo | Funções |
| --- | --- |
| `connection` | `conectar`, `usar_conexao`, `inicializar_banco` |
| `materias` | `cadastrar_materia`, `listar_materias` |
| `conteudos` | `cadastrar_conteudo`, `listar_conteudos`, `listar_todos_conteudos` |
| `questoes` | `cadastrar_questao`, `buscar_questao`, `listar_questoes`, `listar_questoes_por_conteudo`, `questao_em_uso`, `atualizar_questao`, `excluir_questao` |
| `alternativas` | `cadastrar_alternativa`, `listar_alternativas`, `buscar_alternativa_correta`, `excluir_alternativas` |
| `tentativas` | `registrar_tentativa`, `buscar_tentativa`, `atualizar_observacao`, `listar_tentativas_por_questao`, `listar_todas_tentativas`, `calcular_desempenho`, `resumir` |
| `tentativa_erros` | `registrar_erros`, `listar_erros_por_tentativa`, `listar_todos_erros` |
| `simulados` | `cadastrar_simulado`, `buscar_simulado`, `listar_simulados`, `listar_questoes_do_simulado`, `marcar_finalizado` |

`listar_todas_tentativas` e `calcular_desempenho` deixam de fora as respostas de simulados ainda abertos.

## `utils`

`utils/colors.py` tem os códigos de cor usados pela interface. `utils/utils.py` está vazio.
