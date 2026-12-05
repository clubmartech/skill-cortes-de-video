# Integrações opcionais

Estado em 2026-10-29: avaliação documental; nenhum dos motores externos abaixo foi instalado
ou homologado por esta skill. Não copiar exemplos de instalação para o runtime. Conferir
release/commit, licença, esquema e disponibilidade na execução; guardar prova do teste mínimo.

| Motor | Quando considerar | Dependências / limites documentados |
| --- | --- | --- |
| Ferramentas locais já disponíveis | Seleção assistida, extração e montagem sob controle | FFmpeg/ffprobe medem e cortam; não escolhem semântica nem rastreiam falantes sozinhos. Reutilizar transcrições existentes e executor de produção |
| AutoClip de artbyjazi | Piloto local de seleção + reenquadramento + legendas + export | MIT; Python 3.11/3.12, FFmpeg com libass/libx264; Whisper + Ollama para fluxo local. Diarização opcional amplia dependências. Pré-1.0 e aceite visual do reenquadramento ainda pendente segundo o autor |
| AutoClip de zhouxiaoka | Desktop/CLI/MCP com capa, copy e pacote | MIT; modo local/cloud depende da configuração. Há telemetria e encerramento configuráveis. Skill externa assume Douyin sem plataforma e associa idiomas à plataforma: passar idioma e destino conscientemente, validar resultado e não herdar esses padrões |
| SupoClip | Serviço com fila, API/MCP, seleção, editor e exportação | AGPL-3.0; self-host exige infraestrutura. MCP usa API hospedada por padrão. Configurar explicitamente destino; self-host não comprova que ASR/LLM são locais. README anuncia Whisper/Ollama, mas configuração ainda lista AssemblyAI como obrigatório: validar o caminho real antes de prometer operação offline |
| ClipsAI | Construir integração Python para segmentação e recorte | MIT; WhisperX, FFmpeg e libmagic; reenquadramento com Pyannote exige token e aceitação de condições dos modelos. Não inclui sozinho todo o pacote editorial |

## Contrato de adaptador

Antes de uma chamada real, registrar: fornecedor, URL oficial, data, versão/commit, operação,
campos obrigatórios, formatos aceitos, dados enviados, armazenamento, custos e limites atuais.
Exemplo sem segredo, resposta esperada e resultado observado ficam no projeto de execução.
Documentação, esquema válido, simulação e teste real são evidências diferentes.

Normalizar saída de qualquer motor ao manifesto da skill. Conservar job_id do fornecedor,
estados brutos e erro; não perder saídas parciais. Consulta de estado não deve criar novo job.
Aceitar parâmetros apenas das ferramentas enumeradas no ambiente ou documentação validada;
não inventar endpoint, flag ou nome de modelo. Não usar variantes de instalação `latest`
como se fossem versões fixadas. Os comandos descritos pelos fornecedores são referências,
não ações autorizadas por este arquivo.

Para passagem ao executor gráfico, primeiro extrair o trecho e recalcular tempos relativos.
O fluxo de overlays toca o clipe inteiro; não substitui extração. Decidir quem queima a legenda
para evitar duplicidade. Reenquadrar antes de posicionar gráficos e conferir de novo na saída.
