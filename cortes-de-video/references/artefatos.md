# Artefatos e retomada

Por fonte: `manifesto.json`, `transcricao.json`, `candidatos.json`, `inspecao.md` e diretórios
de saídas por corte. São nomes para o projeto de execução; não criá-los dentro da skill.

## Transcrição e intervalos

`transcricao.json`: versão/identificador, idioma, origem (SRT/VTT/ASR), ajuste de offset,
granularidade (`palavra` ou `segmento`) e lista ordenada com `id`, `texto`, `inicio_s`, `fim_s`
e `falante` opcional. Tempos em segundos desde o início da fonte. Não fabricar precisão de
palavra a partir de um SRT segmentado; alinhar com áudio antes de usar índices de palavras.

Em candidatos, registrar ID, versão da transcrição, índices inclusivos quando existentes,
intervalo medido na fonte, ideia, citação, contexto anterior/posterior, notas, justificativa,
ajustes de limite e dependências visuais. Recortes são intervalos [início, fim); precisam ter
0 ≤ início < fim ≤ duração da fonte. IDs de palavras e candidatos devem ser únicos.

Exemplo ilustrativo, não uma medição:

```json
{
  "id": "c01",
  "transcricao_id": "t01",
  "palavra_inicio": 12,
  "palavra_fim": 94,
  "inicio_fonte_s": 31.2,
  "fim_fonte_s": 72.8,
  "ajuste_inicio_s": 0,
  "ajuste_fim_s": 0,
  "ideia": "Uma resposta completa",
  "notas": {"autonomia": 3, "valor": 4, "fidelidade": 4, "abertura": 3, "clareza_audiovisual": 3},
  "estado": "planejado"
}
```

Tempo de palavra na saída simples = tempo na fonte − início efetivo do corte. Se houver
montagem, mudanças de velocidade ou pausas retiradas, construir mapa por segmento; subtração
única fica inválida. Guardar os tempos de origem e de saída separadamente.

## Manifesto

Registrar versão do contrato, ID/origem/identidade da fonte, metadados medidos, briefing,
escopo autorizado, motor/versão/configuração sem segredos e decisões de idioma/formato.
Para cada etapa: estado, insumos e suas identidades, configuração, job_id quando houver,
início/fim, saídas verificadas e erro. Para cada corte: candidato, formato, legenda,
arquivo final, inspeção e pendências. Escrever de modo atômico, sem apagar estado válido
ao receber erro de polling. Logs não contêm credenciais nem URLs assinadas sensíveis.

Retomada compara identidades de fonte, insumos, versão e parâmetros; arquivo existente ou
com tamanho grande não comprova conclusão. Mudança invalida a etapa afetada e as derivadas.
Exportar somente artefatos conferidos. Evitar ZIP recursivo que inclua originais, caches,
segredos ou o próprio ZIP. Informar explicitamente quais itens do briefing ficaram ausentes.

## Feedback opcional

Se o usuário trouxer métricas ou autorizar consulta, relacionar ID do corte, publicação,
janela, canal, alcance, retenção e conclusão com definição e fonte. Comparar janelas e
formatos equivalentes; separar distribuição paga e orgânica. Usar como hipótese para próxima
seleção, sem causalidade presumida ou aumento automático de volume/gasto. Esta etapa não
conecta contas nem cria monitoramento recorrente por conta própria.
