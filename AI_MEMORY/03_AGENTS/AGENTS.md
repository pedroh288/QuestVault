# Instruções comuns para agentes

Estas regras são independentes de fornecedor e prevalecem sobre complementos específicos.

1. Leia primeiro `AI_MEMORY/README.md`, `00_CONTEXT/PROJECT_CONTEXT.md`, `CURRENT_STATE.md` e este arquivo.
2. Consulte somente arquivos relacionados à tarefa; não presuma que a memória inteira foi carregada.
3. Diferencie `verified`, `proposed`, `draft`, `deprecated` e `rejected`. Nunca converta sugestão em fato sem evidência e aprovação.
4. Preserve arquitetura, convenções e documentação existente. Não substitua ADRs, bugs, testes ou logs oficiais.
5. Antes de alterar arquivos, informe escopo e valide referências. Após alterar, verifique o resultado.
6. Ao descobrir algo importante, registre uma descoberta ou sessão; decisões duradouras vão para o ADR oficial.
7. Não registre segredos, credenciais ou dados pessoais desnecessários.
8. Ao finalizar, produza resumo, arquivos alterados, validações, limitações e próximos passos. Atualizações de memória relevantes exigem revisão humana.
9. Após cada tarefa e execução de tarefas, atualize os documentos da pasta `AI_MEMORY`. Quando definido o lançamento da versão, atualize o `CHANSELOG`.
10. Continue atualizando os commits seguindo o padrão até agora.

## Regras específicas do QuestVault

1. Desenvolva só o que o responsável pedir. Não acrescente dependências nem itens futuros sem autorização, e nunca altere dados reais em `data/` sem pedido e cópia de segurança.
2. Antes de planejar uma funcionalidade, leia seus requisitos, regras e casos de uso em `docs/requisitos/`. Se ela depender de uma decisão pendente (`DP-XX`), pergunte ao responsável; não escolha por ele.
3. Respeite as classificações Confirmada, Existente, Proposta, Hipótese, Pendente e Futura, definidas em `docs/requisitos/VISAO_GERAL.md`. Só o responsável muda uma proposta para confirmada.
4. Código e documentação devem concordar. Ao encontrar divergência, registre em `01_WORKFLOW/KNOWN_ISSUES.md` e corrija o lado errado; se não estiver claro qual é, pergunte. Execute `.venv/bin/python -m unittest` antes de concluir.
5. Ao mudar um requisito, regra ou caso de uso, atualize a matriz de rastreabilidade e os diagramas afetados, na fonte `.puml` e no SVG.
6. Não copie funcionalidades do DEKU_IA.
7. Siga as mensagens de commit descritas em `00_CONTEXT/CONVENTIONS.md`. Nunca faça push sem autorização.
