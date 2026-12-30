# Estado e Próximos Passos

> **Retrato histórico de 2026-11-30**, anterior à interface, aos serviços e à versão 1 do banco. Para a situação atual, veja o [estado do projeto](../AI_MEMORY/00_CONTEXT/CURRENT_STATE.md).

## Concluído

- Esquema SQLite para catálogo de estudo, histórico e estrutura de simulados.
- Inicialização automática do banco e ativação de chaves estrangeiras.
- Operações de cadastro e consulta de disciplinas e conteúdos.
- Operações de cadastro, consulta, listagem e exclusão de questões.
- Gestão de alternativas.
- Registro de tentativas e cálculo de desempenho global.
- Classificação de motivos de erro por tentativa.

## Pendente ou apenas previsto

| Item | Evidência |
| --- | --- |
| Ponto de entrada da aplicação | `main.py` está vazio. |
| README para quem chega ao projeto | `README.md` raiz está vazio; a documentação vive agora em `docs/`. |
| Interface (CLI, GUI ou API) | Não há código de apresentação. |
| Casos de uso/serviços | Os diretórios `services/` e `models/` aparecem só em `notes.md`. |
| Simulados | Tabelas existem, mas não há módulo Python nem fluxo de uso. |
| Importação e exportação | Apenas planejadas em `notes.md`. |
| Testes automatizados versionados | Os scripts de `test/` são manuais e estão ignorados. |
| Declaração de dependências | Não há `requirements.txt` ou equivalente. |

## Prioridade sugerida

1. Criar um `main.py` com uma CLI mínima e inicialização explícita do banco.
2. Transformar os scripts de demonstração em testes automatizados e versioná-los.
3. Definir regras completas de uma questão de múltipla escolha — por exemplo, quantidade mínima de alternativas e exatamente uma correta.
4. Implementar o módulo de simulados já previsto no esquema.
5. Adicionar consultas de análise por disciplina, conteúdo, dificuldade e categoria de erro.
6. Atualizar o README raiz para apontar para `docs/README.md` quando a interface de uso estiver definida.

## Riscos técnicos a tratar antes de crescer

- A exclusão de registros pai não é uniforme: alternativas e causas de erro fazem cascata, enquanto tentativas não. Defina uma política para histórico antes de expor exclusões na interface.
- O cadastro de uma questão e de suas alternativas não é transacional como um único caso de uso.
- As consultas retornam tuplas posicionais, o que pode ficar frágil conforme o número de campos aumentar. Modelos, `sqlite3.Row` ou dataclasses podem melhorar a legibilidade depois que a interface for criada.
- Ainda não há migrações de banco. Alterações futuras em `schema.sql` não devem depender apenas de `CREATE TABLE IF NOT EXISTS` quando o banco já possuir dados.
