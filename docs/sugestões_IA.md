# Sugestões da IA: comandos com barra

| Campo | Informação |
|---|---|
| Data | 2026-12-30 |
| Autor | Claude Code, a pedido de @pedroh288 |
| Estado | Sugestões; nada além da seção 1 foi aprovado ou implementado |

## 1. O que já existe

| Comando | O que faz | Também aceita |
|---|---|---|
| `/ajuda` | Lista os comandos e as teclas | `/help` |
| `/status` | Mostra o total de matérias, conteúdos, questões e tentativas, os quizzes e simulados em aberto e o aproveitamento | |
| `/versão` | Mostra a versão do programa | `/versao`, `/version` |

Maiúsculas e acentos não importam. Os comandos funcionam em qualquer pergunta e não interrompem o que está em andamento.

**Limite atual:** em um campo de texto livre, como o nome de uma matéria, um comando desconhecido é aceito como texto, porque a barra pode fazer parte da resposta (`/etc`, por exemplo). Portanto, `/statos` digitado ali viraria o nome da matéria.

## 2. Sugestões, por prioridade

### Prioridade alta

| Sugestão | Por que ajuda |
|---|---|
| Mostrar a lista de comandos ao digitar `/` | Ninguém precisa decorar os nomes. |
| "Você quis dizer `/status`?" para nomes parecidos | Resolve o limite descrito acima. |
| `/questões`, `/simulados`, `/histórico` e `/matérias` | Vão direto à tela, sem passar pelo menu. |
| `/menu` | Volta ao menu principal de qualquer lugar. |

### Prioridade média

| Sugestão | Por que ajuda |
|---|---|
| `/quiz 10` | Começa um quiz de 10 questões, sem perguntar os filtros. |
| `/continuar` | Retoma o último quiz ou simulado em aberto. |
| `/erros` | Mostra os erros ainda sem classificação, que são o foco do projeto. |
| `/buscar palavra` | Encontra questões pelo enunciado. Hoje só há filtros. |
| `/backup` | Copia o banco para um arquivo com a data. Hoje a cópia é manual. |

### Prioridade baixa

| Sugestão | Por que ajuda |
|---|---|
| `/sair` e `/limpar` | Equivalem a `Ctrl+Q` e `Ctrl+L`. |
| `/novidades` | Mostra as mudanças da versão atual, a partir do changelog. |

## 3. O que não recomendo

- **Comandos que apagam**, como `/excluir 12`: um número errado apagaria a questão errada. A exclusão deve continuar no menu, com confirmação.
- **Muitos sinônimos:** dificultam a ajuda e podem conflitar com comandos futuros.

## 4. Decisões necessárias

1. O que fazer com o que está em andamento quando um comando muda de tela? Sugestão: pedir confirmação durante um cadastro. Quizzes e simulados já ficam salvos.
2. `/quiz` e outros comandos podem receber valores, como `/quiz 10`? Sugestão: sim, sempre opcionais.

## 5. Por onde começar

Sugiro a lista ao digitar `/` junto com "Você quis dizer?", na próxima versão. As duas tornam os comandos atuais mais fáceis de usar e não dependem das decisões acima.
