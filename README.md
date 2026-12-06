# eng_requisitos: Sistema de Entrega de Protótipos e Chat de Validação

Projeto da disciplina de Engenharia de Requisitos. Uma crew do CrewAI simula
uma engenheira de requisitos e quatro stakeholders para cobrir as fases de
**elicitação**, **negociação** e **especificação**. As fases de **análise** e
**validação** ficam com o grupo, a partir dos arquivos gerados em `output/`.

| Fase | Responsável |
|---|---|
| Elicitação | Agentes (engenheira escolhe a técnica e entrevista as 4 personas) |
| Análise | Grupo |
| Negociação | Agentes (modelo Win-Win mediado pela engenheira) |
| Especificação | Agente engenheira (IEEE 29148 + cartões Volere) |
| Validação | Grupo |

## Personas (`agents/`)

| Arquivo | Persona | Papel |
|---|---|---|
| `engenheiro_de_requisitos.jsonc` | Patrícia Andrade | Engenheira de requisitos sênior: escolhe a técnica, media a negociação e redige o documento |
| `stakeholder_comprador.jsonc` | Helena Duarte | Comprador: sócia-diretora da consultoria (custo, prazo, registro formal das aprovações) |
| `stakeholder_usuario_final.jsonc` | Marcos Oliveira | Usuário final: cliente da Secretaria de Saúde que valida protótipos (pouco técnico, usa celular) |
| `stakeholder_designer.jsonc` | Juliana Sato | Designer UX/UI (feedback contextualizado, comparação de versões, acessibilidade) |
| `stakeholder_desenvolvedor.jsonc` | Rafael Costa | Desenvolvedor: tech lead das builds e do servidor (segurança, versionamento, CI/CD) |

As personas têm interesses que se chocam de propósito (chat síncrono x
assíncrono, link sem login x autenticação forte, quem pode publicar protótipos,
escopo x orçamento), para que a negociação tenha conflitos reais.

## Fluxo da crew (`crew.jsonc`)

1. `escolha_tecnica_elicitacao`: a engenheira lê `descricao_sistema.md`, compara técnicas e escolhe uma, com roteiro → `output/01-plano-elicitacao.md`
2. `elicitacao_*` (4 tasks): cada stakeholder responde ao roteiro → `output/elicitacao/*.md`
3. `registro_elicitacao`: necessidades brutas (NEC-xx) e conflitos (CON-xx) com alternativas → `output/02-registro-elicitacao.md`
4. `negociacao_*` (4 tasks): cada stakeholder se posiciona sobre os conflitos e prioriza em MoSCoW → `output/negociacao/*.md`
5. `ata_negociacao`: diálogo simulado, decisões (DEC-xx) e priorização acordada → `output/03-ata-negociacao.md`
6. `documento_requisitos`: documento IEEE 29148 com cartões Volere e matriz de rastreabilidade → `output/04-documento-requisitos.md`

A descrição do sistema está em `descricao_sistema.md`.

## Como rodar

```
uv sync
```

Crie um `.env` com a chave do Gemini:

```
GEMINI_API_KEY=sua_chave
CREWAI_TRACING_ENABLED=true
```

Execute:

```
crewai run
```
