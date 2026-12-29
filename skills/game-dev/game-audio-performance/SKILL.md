---
name: game-audio-performance
description: Diagnosticar travadas, latência, memória e continuidade de áudio em jogos web e nativos. Use em carregamento, streaming, áudio espacial, muitas fontes e troca de dispositivos.
metadata:
  version: "1.0.0"
---

# Desempenho de áudio em jogos

## Medir o caminho do evento até o som

- Descubra motor, mixer ou middleware, plataforma, dispositivo de saída, taxa de amostragem, tamanho de bloco, número de canais, decodificadores e política de foco. Use o conteúdo do projeto autorizado para o teste. Registre tempo do pedido, enfileiramento, decodificação, início agendado e primeiro bloco de áudio. Só declare latência acústica medida quando houver captura de saída apropriada.
- Com blocos de 256 amostras a 48 kHz, cada período dura cerca de 5,33 ms. Esse intervalo é diferente do orçamento de renderização. Correlacione picos na thread de áudio, underruns, GC, E/S, carregamento de setor e ocupação do mixer com o mesmo relógio ou marcadores sincronizados. Evite alocações, locks bloqueantes e logs frequentes no callback em tempo real.
- Crie uma rota com primeiro som após o menu, passos em superfícies diferentes, múltiplos disparos ou impactos, fala, mudanças de recinto, transição de música, pausa, perda de foco e retorno. Teste também o caso de dispositivo ausente ou desconectado. Não use a média de FPS como evidência de continuidade.

## Escolher o que carregar

| Origem | Experimento | Verificação |
| --- | --- | --- |
| Efeitos curtos de resposta imediata | Decodificar antes do controle e reutilizar o buffer | Primeiro disparo e memória após trocar de cena |
| Música, diálogo ou ambiente extenso | Streaming com prebuffer medido e troca de segmentos | Seek, loop sem clique, interrupção de disco e retomada |
| Multidão ou combate | Pool de vozes, prioridade e virtualização por audibilidade | Alertas importantes, direção e retomada na posição temporal correta |
| Acústica e espacialização | Compartilhar envios de reverb e escalonar oclusão de fontes distantes | Portas móveis, transição suave, fones e saída estéreo |

Calcule PCM por duração × taxa × canais × bytes por amostra. Um minuto estéreo a 48 kHz em float32 exige cerca de 22 MiB decodificados. Conte cópias de entrada, buffers de streaming e caudas de efeitos. Evite dois decodificadores para o mesmo som. Preserve fontes de alta qualidade e teste o codec de entrega em cada alvo. Confira loops, fase, headroom e diálogos no mix completo.

## Ciclo de vida

Na web, separe download e decodificação da abertura ou retomada da saída após um gesto aceito. Quando disponível, considere contexto offline para preparar buffers. Teste autoplay bloqueado, iframe, gesto de início, retomada e ausência da API. Um clique deve iniciar uma única sessão mesmo com downloads pendentes. Em nativo, use as ferramentas do middleware para identificar vozes reais e virtuais, filas de disco e custo DSP. Preserve o áudio crítico mesmo quando o FPS cair.

Verifique que timers, listeners, nós, bancos e streams são liberados pelo proprietário. Não descarte recursos compartilhados em uso. Repita a rota com cold start, cache quente e armazenamento lento. Compare vozes simultâneas, glitches, memória estabilizada, latência, continuidade e inteligibilidade com volume equivalente. Registre o que exigiu avaliação auditiva e o que foi efetivamente ouvido ou medido.
