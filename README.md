# eng_requisitos: Sistema de Entrega de Protótipos e Chat de Validação

Projeto da disciplina de Engenharia de Requisitos. Uma crew do CrewAI simula
uma engenheira de requisitos e quatro stakeholders para cobrir a **elicitação**
(exceto o questionário), a **negociação** e a **verificação** do documento de
requisitos. O questionário com pessoas reais, a **análise**, a
**especificação** (redação do `documento_requisitos.pdf`) e a **validação**
ficam com o grupo.

| Fase | Responsável |
|---|---|
| Elicitação | Agentes (engenheira escolhe as 3 melhores técnicas, exceto questionário, e as executa com as 4 personas) + grupo (questionário com pessoas reais) |
| Análise | Grupo |
| Negociação | Agentes (modelo Win-Win mediado pela engenheira) |
| Especificação | Grupo (`documento_requisitos.pdf` na raiz do projeto) |
| Verificação | Agente engenheira (confere o PDF contra a ISO/IEC/IEEE 29148 e a ata da negociação) |
| Validação | Grupo |

## Personas (`agents/`)

| Arquivo | Persona | Papel |
|---|---|---|
| `engenheiro_de_requisitos.jsonc` | Patrícia Andrade | Engenheira de requisitos sênior: escolhe as técnicas, media a negociação e verifica o documento do grupo |
| `stakeholder_comprador.jsonc` | Helena Duarte | Comprador: sócia-diretora da consultoria (custo, prazo, registro formal das aprovações) |
| `stakeholder_usuario_final.jsonc` | Marcos Oliveira | Usuário final: cliente da Secretaria de Saúde que valida protótipos (pouco técnico, usa celular) |
| `stakeholder_designer.jsonc` | Juliana Sato | Designer UX/UI (feedback contextualizado, comparação de versões, acessibilidade) |
| `stakeholder_desenvolvedor.jsonc` | Rafael Costa | Desenvolvedor: tech lead das builds e do servidor (segurança, versionamento, CI/CD) |

As personas têm interesses que se chocam de propósito (chat síncrono x
assíncrono, link sem login x autenticação forte, quem pode publicar protótipos,
escopo x orçamento), para que a negociação tenha conflitos reais.

## Fluxo da crew (`crew.jsonc`)

1. `escolha_tecnica_elicitacao`: a engenheira lê `descricao_sistema.md`, pontua pelo menos 6 técnicas (o questionário fica de fora, pois é aplicado pelo grupo), escolhe as 3 melhores (T1, T2, T3) e monta um instrumento para cada uma → `output/01-plano-elicitacao.md`
2. `elicitacao_*` (4 tasks): cada stakeholder responde aos três instrumentos → `output/elicitacao/*.md`
3. `registro_elicitacao`: necessidades brutas (NEC-xx) com técnica de origem, contribuição de cada técnica e conflitos (CON-xx) com alternativas → `output/02-registro-elicitacao.md`
4. `negociacao_*` (4 tasks): cada stakeholder se posiciona sobre os conflitos e prioriza em MoSCoW → `output/negociacao/*.md`
5. `ata_negociacao`: diálogo simulado, decisões (DEC-xx) e priorização acordada → `output/03-ata-negociacao.md`
6. `verificacao_documento`: lê `documento_requisitos.pdf` (redigido pelo grupo) com a ferramenta `tools/ler_pdf.py` e verifica a qualidade de cada requisito (ISO/IEC/IEEE 29148), a consistência, a cobertura das DEC-xx e das NEC Must e a matriz de rastreabilidade, listando defeitos DEF-xx → `output/04-verificacao-documento.md`

Coloque o `documento_requisitos.pdf` na raiz do projeto antes de rodar. Sem ele,
a última task só registra que a verificação não foi realizada.

A descrição do sistema está em `descricao_sistema.md`.

## Como rodar

```
uv sync
```

Copie `.env.example` para `.env` e preencha a chave do Gemini (`GOOGLE_API_KEY`,
gerada no Google AI Studio; o nível gratuito basta). A engenheira usa o
`gemini-3-flash-preview` e as personas o `gemini-3.5-flash-lite`. O `.env` está
no `.gitignore` e nunca deve ir para o GitHub.

Execute:

```
crewai run
```
