# AI_MEMORY

Sistema portátil de memória local para agentes de IA. Durante o desenvolvimento, decisões, arquiteturas, descobertas e resultados de conversas podem ser registrados aqui para que uma IA consiga recuperar o contexto em sessões futuras. O conhecimento pertence ao projeto e é armazenado em Markdown versionado com Git; Obsidian é uma interface opcional.

`AI_MEMORY` é um produto deste repositório, não a documentação do repositório inteiro. Ele não deve conter notas pessoais, relatórios específicos de uma implantação ou arquivos de outras pastas. A documentação pública sobre todos os templates fica em `normas_doc/`.

## Como começar

1. Copie esta pasta para o repositório do projeto.
2. Preencha `00_CONTEXT/PROJECT_CONTEXT.md`, `CURRENT_STATE.md`, `TECH_STACK.md` e `CONVENTIONS.md`.
3. Leia `03_AGENTS/AGENTS.md` no início de cada sessão.
4. Use `04_CONTEXT_PACKAGES/CONTEXT_PACKAGE.md` quando a IA não tiver acesso ao repositório.
5. Registre somente resultados relevantes em `02_MEMORY/SESSIONS/` e atualize o estado quando ele mudar.
6. Como pessoa responsável pelo projeto, consulte `norma_HUMANA/README.md` antes da primeira implantação. `norma_IA/README.md` é voltada à operação por agentes.

## Componentes

- `00_CONTEXT`: contexto estável e estado atual.
- `01_WORKFLOW`: tarefas, roadmap e problemas conhecidos.
- `02_MEMORY`: sessões, descobertas, referências e índice de decisões oficiais.
- `03_AGENTS`: instruções comuns e complementos por ferramenta.
- `04_CONTEXT_PACKAGES`: pacotes seletivos para envio manual.
- `norma_IA`: normas de implantação, preenchimento, qualidade e uso.
- `norma_HUMANA`: manual para a pessoa que implanta e mantém a memória.

Esta pasta não substitui `docs/`. ADRs, changelog, development log, bugs, testes, segurança e hardware continuam usando os templates oficiais do repositório; a memória resume e aponta para esses artefatos.

## Limites do template

- Arquivos persistentes da memória ficam somente nas áreas descritas acima.
- Anotações pessoais, rascunhos de análise do repositório e documentos de trabalho não pertencem a esta pasta.
- Um projeto consumidor pode criar registros em `02_MEMORY`, mas deve manter os templates e os registros separados por finalidade.
- Não copie para `AI_MEMORY` o conteúdo integral de `docs/`; use referências para os documentos oficiais.
