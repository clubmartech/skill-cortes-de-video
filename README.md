# cortes-de-video

> Skill para agentes de IA (Claude Code, Codex, Antigravity e outros que leem `SKILL.md`) · grupo **Vídeo**
> Autor: **Dionatha Rodrigues - Club Martech** · licença MIT

Seleciona e prepara cortes de aulas, entrevistas e podcasts longos: transcrição com tempos, trechos autossuficientes, pontuação editorial, reenquadramento por cena, legendas e pacote rastreável de entrega.

**Quando usar.** Use para "tira cortes dessa aula", "acha os melhores trechos", "transforma o podcast em shorts" ou "faz reels desse vídeo longo".

**Quando não usar.** NÃO use para criar vídeo do zero (`producao-de-video`), apenas legendar (`embedded-captions`) ou acrescentar elementos gráficos a um trecho já escolhido (`talking-head-recut`).

Funciona para qualquer empresa, nicho, mercado e país: o que é do seu negócio vem da configuração abaixo,
não do texto da skill.

## Como usar

1. Reúna o vídeo longo e a transcrição com tempos (ou peça que o agente a gere) e diga o formato de saída: vertical, quadrado ou horizontal.
2. Peça os cortes dizendo o objetivo (captar alunos, divulgar episódio) e quantos quer; a skill ranqueia trechos autossuficientes com pontuação editorial.
3. Revise a lista de candidatos e aprove os trechos; o agente ajusta as bordas para cair em pausas de fala.
4. Confira o pacote final: arquivos, legendas e tabela de rastreio de cada corte até o minuto original.

## Exemplo

**Pedido ao agente:**

> Tira 5 cortes de 40 a 60 segundos do episódio de 50 minutos do podcast de finanças pessoais de uma fintech mexicana, para Reels e TikTok.

**O que você recebe:**

Tabela com 5 trechos, minuto inicial e final, nota editorial, gancho sugerido e motivo de ser autossuficiente; bordas ajustadas para pausas de fala; legenda sugerida em espanhol; pacote rastreável com o tempo de cada corte no episódio original e um aviso para o trecho que cita um número sem fonte.

**Script da skill, para conferir instalação e opções** — rode dentro da pasta da skill (`cortes-de-video/` neste repositório ou `~/.claude/skills/cortes-de-video/` depois de instalar):

```bash
python3 scripts/sugerir_borda.py --help
```

## O que vem no repositório

```
SKILL.md
references/
  artefatos.md
  contexto-do-projeto.md
  corte-assistido.md
  criterios-editoriais.md
  integracoes.md
  interface.md
  podcast-e-audio.md
scripts/
  sugerir_borda.py
```

## Configuração

## Contexto do projeto

A skill se adapta ao seu negócio, mercado e país pelo arquivo `CONTEXTO-DO-PROJETO.md` na raiz do projeto
(ou o caminho em `CONTEXTO_PROJETO`). O modelo completo vem neste repositório
(`CONTEXTO-DO-PROJETO.modelo.md`); a skill lê só os campos abaixo. Se faltar algum, o agente pergunta só o que
a tarefa precisa e oferece gravar — nunca inventa.

| Campo | O que é / exemplo |
| --- | --- |
| `mercado.idioma` | ex.: pt-BR, pt-PT, es-MX, en-US |
| `canais.ativos` | site, blog, e-mail, Instagram, LinkedIn, YouTube, WhatsApp, comunidade, mídia paga… |
| `marca.tom_de_voz` | ex.: direto e próximo; técnico e sóbrio; divertido |
| `marca.palavras_evitar` | termos que a marca não usa |
| `marca.config_visual` | caminho do `marca.json` (paleta, fontes, logo) |
| `operacao.repositorio_ativos` | onde ficam imagens, vídeos, sons (ver `ATIVOS_DIR`) |
| `operacao.aprovacao` | quem aprova antes de publicar |
| `operacao.regras_do_projeto` | arquivo de regras/guardrails do projeto, se houver |

Detalhes, exemplos e o que acontece sem cada campo: `references/contexto-do-projeto.md` dentro da skill.

### Variáveis de ambiente

Esta skill **não lê variável de ambiente**.

## Identidade visual (`marca.json`)

Os scripts e modelos visuais leem cores, fontes e logo do `marca.json` (caminho em `MARCA_CONFIG`; padrão
`marca.json` na raiz do projeto). Sem ele, usam uma paleta neutra e avisam. Partida: `marca.exemplo.json`
deste repositório. Para criar a identidade do zero, use a skill
[`identidade-de-marca`](https://github.com/clubmartech/skill-identidade-de-marca).

## Requisitos

**Programas de linha de comando**

- `ffmpeg` — `brew install ffmpeg`
- `ffprobe` — vem com o ffmpeg

**Python 3.10+** — os scripts usam só a biblioteca padrão.

## Instalação

```bash
gh repo clone clubmartech/skill-cortes-de-video
cd skill-cortes-de-video
./instalar.sh                                  # Claude Code, para você (~/.claude/skills)
./instalar.sh claude --projeto ~/meu-projeto   # só num projeto (recomendado: já prepara o contexto)
```

Outros agentes: `./instalar.sh codex` (`~/.agents/skills`), `./instalar.sh antigravity`
(`~/.antigravity/skills`) ou `./instalar.sh todos`. Qualquer agente que leia `SKILL.md` com frontmatter
`name` + `description` funciona: copie a pasta da skill para onde ele procura skills.

Versão já instalada é guardada ao lado como `.<nome>.antes-<data>`; nada é apagado.

Com `--projeto`, o instalador também cria no projeto o `CONTEXTO-DO-PROJETO.md` (a partir do modelo) e o
`marca.json` (a partir do exemplo), **só se ainda não existirem**. Preencha os dois com os dados do seu negócio.

Depois, abra uma sessão nova do agente.

## Como conferir

1. Abra uma sessão nova e peça algo que case com "Quando usar".
2. O agente deve carregar a skill `cortes-de-video` (no Claude Code, `/skills` lista as instaladas).
3. Rode um script com `--help` para conferir dependências e variáveis antes do uso real.

## Skills relacionadas

Da mesma suíte (cada uma tem repositório próprio e todas estão em [`Skills`](https://github.com/clubmartech/Skills)). Sem elas, esta skill funciona e só não encaminha:

- [`acervo-do-curso`](https://github.com/clubmartech/skill-acervo-do-curso)
- [`ganchos-de-video`](https://github.com/clubmartech/skill-ganchos-de-video)
- [`producao-de-video`](https://github.com/clubmartech/skill-producao-de-video)
- [`roteador-de-skills`](https://github.com/clubmartech/skill-roteador-de-skills)
- [`skills-e-agentes`](https://github.com/clubmartech/skill-skills-e-agentes)

Complementares de terceiros, opcionais (se instaladas, a skill aproveita): `embedded-captions`, `talking-head-recut`.

---

**Autor:** Dionatha Rodrigues - Club Martech · [clubmartech.com.br](https://clubmartech.com.br) · Licença [MIT](LICENSE): use, adapte e redistribua mantendo o aviso de copyright.
