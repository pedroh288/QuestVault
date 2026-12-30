# Uso com agentes

Com acesso ao workspace (por exemplo, um agente de código), o agente deve inspecionar os arquivos reais e validar o diff. Em ChatGPT Web, Gemini, Claude ou outra interface sem acesso ao disco, anexe um `CONTEXT_PACKAGE.md` e os arquivos relevantes; não envie o Vault inteiro por padrão.

Ferramentas com integração externa podem oferecer acesso adicional, mas isso depende da configuração e autorização da sessão. Nenhum arquivo específico presume sincronização automática. Use os complementos em `03_AGENTS/` apenas como notas de integração; as regras comuns continuam em `AGENTS.md`.
