# QuestVault — documentação

Este diretório é o ponto de entrada da documentação técnica do QuestVault. Ele reúne dois conjuntos: o **planejamento** do sistema e o **levantamento** do código que já existe. Se os dois divergirem, o planejamento indica para onde o projeto vai e o levantamento, como está hoje.

## Planejamento

- [Visão geral, objetivos e escopo](requisitos/VISAO_GERAL.md): comece por aqui; explica também as classificações usadas nos documentos.
- [Requisitos](requisitos/REQUISITOS.md): funcionais, não funcionais e futuros.
- [Regras de negócio](requisitos/REGRAS_DE_NEGOCIO.md).
- [Especificação dos casos de uso](requisitos/ESPECIFICACAO_CASOS_DE_USO.md).
- [Decisões pendentes](requisitos/DECISOES_PENDENTES.md): o que o responsável ainda precisa definir.
- [Matriz de rastreabilidade](requisitos/RASTREABILIDADE.md).
- [Glossário](requisitos/GLOSSARIO.md).
- [Modelo de dados](arquitetura/MODELO_DE_DADOS.md) e [Arquitetura planejada](arquitetura/ARQUITETURA_PLANEJADA.md).
- [Diagramas UML](arquitetura/diagramas/README.md): casos de uso, classes, sequência, atividades e estados.
- Decisões: [ADR-002](decisoes/ADR-002-tecnologias-iniciais.md), [ADR-003](decisoes/ADR-003-diferenca-entre-quiz-e-simulado.md) e [ADR-004](decisoes/ADR-004-vinculo-entre-tentativa-e-simulado.md). O ADR-001 é o modelo em branco.
- [Registro de desenvolvimento](DEVELOPMENT_LOG.md).

## Levantamento do código existente

O mapa foi elaborado a partir do código, do esquema SQLite, dos testes de demonstração, das anotações em `log/progresso1.txt` e do histórico Git disponível em 30 de novembro de 2026.

### Navegação

- [Mapa do projeto](MAPA_DO_PROJETO.md): objetivo, estado atual, estrutura e fluxo de dados.
- [Arquitetura](ARQUITETURA.md): camadas, dependências e decisões de implementação.
- [Banco de dados](BANCO_DE_DADOS.md): modelo relacional, tabelas, regras e índices.
- [Referência dos módulos](MODULOS.md): funções públicas, entradas, saídas e validações.
- [Desenvolvimento](DESENVOLVIMENTO.md): preparação, inicialização, testes existentes e convenções.
- [Estado e próximos passos](ESTADO_E_PROXIMOS_PASSOS.md): itens concluídos, lacunas e prioridades sugeridas.

### Escopo do levantamento

Foram examinados todos os arquivos do projeto, exceto dependências instaladas em `.venv/`, metadados internos de `.git/` e bytecode gerado em `__pycache__/`. Esses itens não pertencem ao código-fonte do QuestVault. O banco local `data/questvault.db` também foi inspecionado somente para identificar seu estado atual; ele não foi modificado.

> Observação: esta documentação representa os artefatos presentes no diretório e o histórico Git local. Conversas de chat de sessões anteriores não ficam acessíveis automaticamente, portanto só puderam ser refletidas quando registradas nos arquivos do projeto.
