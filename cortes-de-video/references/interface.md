# Interface — cortes-de-video

**Quando entra:** Seleciona e prepara cortes de aulas, entrevistas e podcasts longos: transcrição com tempos, trechos autossuficientes, pontuação editorial, reenquadramento por cena, legendas e pacote rastreável de entrega. Use para "tira cortes dessa aula", "acha os melhores trechos", "transforma o podcast em shorts" ou "faz reels desse vídeo longo". NÃO use para criar vídeo do zero (`producao-de-video`), apenas legendar (`embedded-captions`) ou acrescentar elementos gráficos a um trecho já escolhido (`talking-head-recut`).

**Recebe:** vídeo longo ou fonte autorizada, transcrição se disponível, objetivo, público, idioma, formato e escopo de execução

**Entrega:** candidatos com intervalos medidos e justificativa; quando solicitado, cortes conferidos, legendas, manifesto e pacote condicionado ao briefing

**Fronteira:** Seleciona e prepara cortes de gravação existente. Não cria vídeo do zero nem presume instalação de motor, publicação, envio a terceiro ou gasto. Nota editorial não prevê viralização.

## Componentes de contexto

Os caminhos abaixo são relativos à pasta desta skill (as skills da suíte ficam lado a lado na pasta de skills); se a skill citada não estiver instalada, siga sem ela. Abra somente o componente necessário ao pedido. A instrução atual do usuário e as permissões do ambiente prevalecem sobre estes contratos.

- **Contrato comum** — `../roteador-de-skills/references/interfaces/contrato.md`. Para preservar objetivo, autorização, fontes e passagem de trabalho.
- **Interlocutor** — `../roteador-de-skills/references/interfaces/interlocutor.md`. Ao conversar com o usuário ou distinguir interlocutor de autor da peça.
- **Negócio** — `../roteador-de-skills/references/interfaces/negocio.md`. Quando produto, público, promessa, números ou decisão da empresa importarem.
- **Escrita e linguagem** — `../roteador-de-skills/references/interfaces/linguagem.md`. Quando houver texto destinado a um público ou pessoa que assina.
- **Crenças e princípios documentados** — `../roteador-de-skills/references/interfaces/crencas.md`. Quando uma afirmação representar opinião, convicção, posicionamento ou limite.
- **Narrativa** — `../roteador-de-skills/references/interfaces/narrativa.md`. Quando houver progressão de argumento, história, ensino ou oferta.
- **Imagem e componentes visuais** — `../roteador-de-skills/references/interfaces/imagens.md`. Quando houver capa, fotografia, infográfico, carrossel ou visual de apoio.
- **Vídeo e movimento** — `../roteador-de-skills/references/interfaces/video.md`. Quando houver roteiro, áudio, montagem, animação, legendas ou render.
- **Formatos e documentos** — `../roteador-de-skills/references/interfaces/formatos.md`. Ao escolher o artefato, o canal e o executor de documento ou peça.
- **Evidência de mercado e decisão** — `../roteador-de-skills/references/interfaces/mercado.md`. Quando conteúdo, planejamento, análise ou sistema depender de mercado, comportamento, oferta ou delegação de tarefas; dispensar pesquisa em tarefa simples.

## Relações

- **Se faltar a fonte ou transcrição da aula → acervo-do-curso** (`propria:acervo-do-curso`). Entregue: fonte identificada, objetivo e intervalos procurados. Localização: `../acervo-do-curso/SKILL.md`.
- **Quando for necessário produzir ou conferir os cortes finais → producao-de-video** (`propria:producao-de-video`). Entregue: fonte, candidatos, intervalos medidos, transcrição, formato, autorização e pendências. Localização: `../producao-de-video/SKILL.md`.
- **Se a abertura precisar de ajuste fiel ao trecho → ganchos-de-video** (`propria:ganchos-de-video`). Entregue: fala original, contexto e promessa que o corte entrega. Localização: `../ganchos-de-video/SKILL.md`.
- **Quando o corte já extraído precisar de legenda → embedded-captions** (`externa:embedded-captions`). Entregue: MP4, idioma e palavras revisadas com tempos relativos. Localização: `../embedded-captions/SKILL.md` (skill externa, se instalada).
- **Quando o corte já escolhido precisar de apoios gráficos → talking-head-recut** (`externa:talking-head-recut`). Entregue: MP4 final do trecho, transcrição e função narrativa dos apoios. Localização: `../talking-head-recut/SKILL.md` (skill externa, se instalada).
- **Antes de instalar ou homologar um motor externo → skills-e-agentes** (`propria:skills-e-agentes`). Entregue: versão, esquema, dados enviados, limites e teste mínimo. Localização: `../skills-e-agentes/SKILL.md`.

## Passagem e verificação

Passe objetivo, fatos com fonte, decisões já tomadas, artefatos, restrições e pendências. Reutilize o briefing; pergunte somente o que ainda muda materialmente a execução. Encaminhamento não é autorização para delegar a outro agente, publicar, enviar, gastar ou alterar outro sistema.

Conferir duração, sincronismo, narrativa, texto na tela, áudio, proporção, quadros representativos e arquivo final.

A skill seguinte preserva a distinção entre fato, hipótese, exemplo e proposta. Memória pessoal, voz assinada e fatos do negócio permanecem nas respectivas fontes.
