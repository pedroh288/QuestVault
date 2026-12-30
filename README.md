# QuestVault

Sistema pessoal para guardar questões de estudo, resolvê-las e aprender com os próprios erros.

> Não basta saber quantas questões foram acertadas. É importante entender por que as questões foram erradas e utilizar essa informação para melhorar.

- Questões de múltipla escolha e de verdadeiro ou falso, por matéria, conteúdo e dificuldade.
- Quizzes, com correção a cada questão, e simulados, com correção no final.
- Classificação dos erros: conceito, fórmula, cálculo, interpretação, atenção, estratégia ou chute.
- Histórico de tentativas e desempenho.

Versão atual: **0.3.0**. As mudanças de cada versão estão no [CHANGELOG.md](CHANGELOG.md).

---

# Estrutura do projeto

```text
questvault/
├── main.py        # ponto de entrada
├── interface/     # telas do terminal
├── services/      # regras e casos de uso
├── database/      # SQLite: esquema, conexão e consultas
├── utils/         # cores do terminal
├── tests/         # testes automatizados
├── docs/          # documentação técnica
└── AI_MEMORY/     # contexto para agentes de IA
```

---

# Tecnologias utilizadas

Python 3, SQLite e [Textual](https://textual.textualize.io/), usado na interface.

---

# Instalação

```bash
git clone https://github.com/pedroh288/QuestVault.git
cd QuestVault
python -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
python main.py
```

O programa usa o `.venv` do projeto mesmo sem ativá-lo. O banco é criado em `data/questvault.db` na primeira execução.

Comece em **Matérias e conteúdos**, cadastre uma questão em **Questões** e depois a resolva. As opções podem ser escolhidas pelo número, pelas setas ou com o mouse.

| Tecla | Ação |
| --- | --- |
| `Enter` | Confirma |
| `↑` `↓` | Destacam uma opção |
| `Esc` | Limpa o campo; com ele vazio, volta ou pula |
| `Page Up` `Page Down` | Rolam a conversa |
| `Ctrl+L` | Limpa o que já passou |
| `Ctrl+Q` | Sai |

Em qualquer pergunta, também é possível digitar um comando, sem interromper o que está em andamento:

| Comando | Ação |
| --- | --- |
| `/ajuda` | Lista os comandos e as teclas |
| `/status` | Resume o que há no QuestVault e o desempenho |
| `/versão` | Mostra a versão |

Para executar os testes: `.venv/bin/python -m unittest`. A documentação completa está em [docs/README.md](docs/README.md).

---

# Autores

- [@pedroh288](https://www.github.com/pedroh288).
