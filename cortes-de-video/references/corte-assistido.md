# Corte assistido: fala, tela e autoria

Abra a identidade de marca do projeto (`marca.tom_de_voz`, `marca.config_visual`) e, para conteúdo assinado como opinião ou experiência de uma pessoa, a ficha de voz dela, se existir (ver [contexto do projeto](contexto-do-projeto.md)). Presença em câmera não determina autoria.

| Rota (autoria) | Seleção editorial | Prova visual e sonora |
| --- | --- | --- |
| Institucional (voz da marca) | Uma ideia aplicável por corte; preserve a relação entre decisão, ferramenta e efeito. Gancho não promete mais que o trecho demonstra. | Preserve tela, métrica, código ou diagrama que sustenta a fala. Use efeito sonoro apenas se orientar uma ação ou mudança de estado. |
| Pessoal (voz assinada por uma pessoa) | Preserve a tese, o motivo e a ressalva. Priorize experiência que a pessoa realmente relatou; mantenha pausas que dão sentido e não invente opinião ou CTA pessoal. | Rosto e voz podem conduzir a peça; use tela ou evidência quando a tese depender dela. Compare primeiro com voz sem efeitos. |

## Limites sugeridos pelo áudio

Use `python3 scripts/sugerir_borda.py fonte.mp4 12.4 --janela 0.35` a partir da pasta desta skill. A ferramenta consulta a primeira faixa de áudio e procura uma pausa no intervalo indicado, em processamento local. O tempo pretendido e o sugerido são segundos da mídia original. Ajuste `--limiar-db` e `--minimo` para o material, sem aumentar a janela a ponto de atravessar palavras protegidas. Saída 0: sugestão; 1: não há pausa candidata; 2: entrada ou inspeção inválida. Não escreve nem corta mídia.

Use as palavras vizinhas como limites: dê margem a consoantes, respiração e sílabas átonas. Uma pausa detectada não é prova de ausência de fala: confira o trecho ouvindo e retranscreva a amostra montada. Se não existir pausa segura, mantenha a borda original para revisão ou amplie o trecho. Registre tempo pretendido, candidato, aprovado e motivo no mapa de corte.

## Cursor e enquadramento

Por plano, marque **instante → ação → região necessária → disposição**. Em demos, use cursor/clique visível como evidência de ação somente depois de conferir com a captura e a fala; preserve rótulo, controle e feedback da interface. Comece com recorte fixo por trecho, cartão, split ou horizontal; mova a janela apenas quando a ação muda de região. Se o cursor salta, desaparece ou compete com texto essencial, não interpole às cegas: fixe a região de interesse. Este protocolo não implementa rastreamento automático.

## Acabamento sem trocar o motor

Use FFmpeg/ffprobe para preparar e medir mídia local; registre intervalo, faixa, proporção, FPS, rotação, saída e verificação. HyperFrames continua responsável por composição e render. Use faster-whisper e os verificadores existentes. Não adicione MCP, Remotion, download de referências ou processamento remoto por padrão.

Faça uma amostra com uma emenda difícil e uma ação de tela. Compare-a em 9:16 com o original: sentido preservado, borda audível limpa, controle e feedback legíveis, legenda sincronizada. URL de referência não implica autorização para reutilizar mídia.
