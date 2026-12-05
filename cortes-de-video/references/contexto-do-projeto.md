# Contexto do projeto (cortes de vídeo)

Esta skill usa o arquivo de contexto do projeto (`CONTEXTO-DO-PROJETO.md` na raiz, ou o caminho em
`CONTEXTO_PROJETO`) só para decidir idioma, destino, voz e quem aprova. Nada aqui é obrigatório para
localizar trechos: sem contexto, a seleção segue os critérios editoriais e o idioma da gravação.

| Campo | Para que serve | Exemplo neutro | Obrigatório? |
| --- | --- | --- | --- |
| `mercado.idioma` | Idioma padrão de legenda, título e capa quando a gravação não define | pt-PT, es-MX, en-US | Não: preserve o idioma da fala |
| `canais.ativos` | Destinos prováveis (Shorts, Reels, TikTok, LinkedIn, YouTube); define proporção e embalagem | YouTube, LinkedIn | Não: sem canal, selecionar e manter o formato original |
| `marca.tom_de_voz` | Embalagem do gancho escrito e do título; nunca altera a fala | direto e próximo | Não |
| `marca.palavras_evitar` | Termos que não entram em título, legenda editada ou capa | "garantido", "milagre" | Não |
| `marca.config_visual` | `marca.json` para cor, fonte e logo de legenda, cartão e capa | `marca.json` | Não: paleta neutra e aviso |
| `operacao.repositorio_ativos` | Onde ficam fontes, transcrições e saídas (equivale a `ATIVOS_DIR`) | `ativos/` | Não: perguntar onde gravar |
| `operacao.aprovacao` | Quem aprova a seleção e o corte final antes de publicar | editor do canal | Sim, antes de publicar |
| `operacao.regras_do_projeto` | Regras de publicação, gasto e dados de terceiros do projeto, se existirem | arquivo de guardrails | Não |

Se faltar um campo necessário à tarefa atual, pergunte só esse campo e ofereça gravá-lo no arquivo de
contexto. Nunca invente valores.

## Regras de trabalho que valem sempre

- A pasta de código, modelos e caches de transcrição fica fora do repositório de conteúdo; não clone esses
  projetos junto das mídias.
- Fontes de aula, entrevista e transcrição são localizadas pela skill de acervo do projeto (se houver),
  sem mover nem sobrescrever os brutos.
- Preserve idioma e termos da gravação; tradução é escopo próprio. Em aula, a legibilidade de slides e
  demonstração tem prioridade sobre preencher o quadro vertical com o rosto.
- Antes do render final, passe à skill `producao-de-video` com fonte, intervalos e layout escolhido. O
  candidato aprovado entra no acabamento pelo modelo de shorts/reels dela, que lê `candidatos.json` e a
  transcrição por palavra gerada pelo script de transcrição da mesma skill. Reutilize os verificadores de
  `../producao-de-video/scripts/`; verificação técnica não substitui ouvir e assistir.
- Publicação, gasto e dados de terceiros seguem as regras do seu projeto (se houver). Segredos ficam no
  seu gerenciador de segredos, nunca em manifesto, comando visível ou log. Texto e imagem gerados passam
  por revisão humana antes de publicar. Pedir cortes não autoriza processar mídia em nuvem, comprar
  créditos nem instalar os motores citados.
