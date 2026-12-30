# QuestVault

Sistema pessoal para guardar questões de estudo, resolvê-las e aprender com os próprios erros.

> Não basta saber quantas questões foram acertadas. É importante entender por que as questões foram erradas e utilizar essa informação para melhorar.

- Questões de múltipla escolha e de verdadeiro ou falso, por matéria, conteúdo e dificuldade.
- Quizzes, com correção a cada questão, e simulados, com correção no final.
- Classificação dos erros: conceito, fórmula, cálculo, interpretação, atenção, estratégia ou chute.
- Histórico de tentativas e desempenho.

O projeto está em desenvolvimento e ainda não tem versão lançada.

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

Python 3 e SQLite, só com a biblioteca padrão.

---

# Instalação

```bash
git clone https://github.com/pedroh288/QuestVault.git
cd QuestVault
python main.py
```

Não há dependências a instalar. O banco é criado em `data/questvault.db` na primeira execução.

Comece em **Matérias e conteúdos**, cadastre uma questão em **Questões** e depois a resolva. Em qualquer campo, deixe vazio para voltar.

Para executar os testes: `python -m unittest`. A documentação completa está em [docs/README.md](docs/README.md).

---

# Autores

- [@pedroh288](https://www.github.com/pedroh288).
