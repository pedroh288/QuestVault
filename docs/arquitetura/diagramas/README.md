# Diagramas

Diagramas UML do modelo **planejado** do QuestVault. Cada um tem a fonte editável em PlantUML (`.puml`) e a exportação em SVG, com o mesmo nome.

| ID | Documento | Diagramas |
|---|---|---|
| DIAG-001 | [Casos de uso](CASOS_DE_USO.md) | CDU-01 |
| DIAG-002 | [Classes](CLASSES.md) | CLS-01 |
| DIAG-003 | [Sequência](SEQUENCIA.md) | SEQ-01 a SEQ-06 |
| DIAG-004 | [Atividades](ATIVIDADES.md) | ATV-01 a ATV-05 |
| DIAG-005 | [Estados](ESTADOS.md) | EST-01, EST-02 |

## Padrão adotado

- `TEMPLATES` não tem modelo de diagrama. Suas normas definem o local (`docs/arquitetura/`) e a numeração. A tabela de identificação e a divisão em cinco páginas seguem o DEKU_IA.
- O DEKU_IA usa Mermaid. Aqui foi usado PlantUML, previsto na solicitação do responsável, porque tem notação própria para casos de uso e raias de atividades.
- Arquivos: `TIPO-NN-titulo-curto`, em minúsculas e sem acentos no título.
- `_estilo.iuml` guarda o estilo comum e não é um diagrama.

## Como gerar os SVG

Requer Java, Graphviz e o arquivo `plantuml.jar`. As exportações atuais usaram a versão 1.2025.4. Dentro desta pasta:

```bash
java -jar /caminho/para/plantuml.jar -nometadata -tsvg *.puml
```

## Manutenção

- Edite sempre o `.puml`, nunca o SVG, e gere a exportação na mesma mudança.
- Ao mudar uma regra ou caso de uso, revise os diagramas pela [matriz de rastreabilidade](../../requisitos/RASTREABILIDADE.md).
