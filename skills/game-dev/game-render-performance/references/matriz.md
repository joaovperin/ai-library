# Matriz de diagnóstico

## Baseline reproduzível

Use o perfil de produção comparável e o mesmo save ou replay. Registre revisão, data, GPU efetiva, driver, energia, temperatura quando disponível, resolução de render e de saída, qualidade, VSync, limitadores, monitor, modo de janela, versões de toolchain e processos concorrentes. Não encerre aplicativos do usuário. Se outro jogo ou processo dominar a máquina, marque o ensaio como contaminado e adie o teste concorrente.

Separe inicialização fria, cache quente, jogo estável e sessões longas. Repita em ordem alternada, por exemplo A, B, B, A. Guarde a distribuição de cada execução e registre a duração e o número de amostras. Não deduza o p99 de 12 quadros. Preserve os piores eventos e suas causas. Não some tempos simultâneos de CPU e GPU nem confunda o inverso da mediana com FPS efetivamente apresentado.

Com uma série de intervalos positivos em milissegundos, um por linha, rode `python scripts/frame_stats.py captura.txt --target 120` a partir da pasta da skill. Use o arquivo exportado pelo jogo ou profiler, sem nomes de colunas nem timestamps absolutos. O script não captura o jogo. Passe o alvo pedido ou omita-o. O cálculo usa percentil pelo posto superior e vazão pela duração total. A interpretação depende do relógio usado na coleta.

## Escolher o instrumento

| Ambiente | Onde começar | Cuidado |
| --- | --- | --- |
| WebGL e WebGPU | Trace do navegador, contadores do motor, timers ou timestamps se disponíveis | Compositor, abas em segundo plano, resultados inválidos e bloqueio da fila |
| Unity | Profiler do player, Frame Debugger, capturas de memória e render pipeline ativo | Editor, compilação inicial de variantes, lotes quebrados, coleta de lixo e escala do pipeline |
| Unreal | Insights, estatísticas por thread, perfil GPU, residência de texturas e conteúdo cozido | Editor, PSO tardio, custo de streaming, atualização de sombras e geometria virtualizada |
| Godot | Profiler, monitores, visual profiler quando disponível e build exportado | Renderer escolhido, recursos compartilhados, física, sinais e nós persistentes |
| Nativo ou customizado | Marcadores do motor, captura gráfica compatível e telemetria do SO | Comandos assíncronos, barreiras, filas sobrepostas e leituras CPU que forçam sincronização |
| Mobile e XR | Aparelho real, compositor, cadência de cada olho e sessão até estabilização térmica | Reprojeção, refresh variável, resolução dinâmica, tile memory e consumo |
| Jogo 2D | Sprite batches, atlas, ordenação, clipping de UI, partículas e overdraw de transparências | Mudança de blend, fonte ou material, alpha premultiplicado e bordas entre tiles |

Confira o suporte real na versão instalada. Se não houver acesso ao alvo, separe hipóteses, evidência estática e medições reais.

## Padrões de falha

- **Primeiro uso.** Marque descoberta, download, descompressão, parse, upload, compilação, criação de pipelines e primeiro uso de sombras, transparência, partículas, efeitos e áudio. Simule uma primeira aparição fora da vista inicial. Aqueça apenas o conjunto necessário para o primeiro trecho. Um loading que carrega o mundo inteiro pode aumentar a latência e o pico de memória.
- **Streaming.** Estime distância de prefetch pela velocidade relativa máxima × latência de cauda medida até o recurso utilizável. Adicione margem para giro, corte, teleporte e variação do armazenamento. Priorize a região visível, limite uploads por quadro, cancele pedidos obsoletos e separe orçamentos de staging e residência. Verifique que o fallback aparece durante a troca e é liberado depois.
- **Travada periódica.** Correlacione jobs, reconstrução de listas, coleta de lixo, compilação, autosave, áudio, física e ticks de rede. Separe o tempo de espera do tempo de execução. Teste FPS baixo e alto. Preserve determinismo, input e colisão ao limitar subpassos de física.
- **Crescimento de memória.** Repita carga, ação, pausa, retorno ao menu e troca de nível. Conte recursos vivos por proprietário e amostre memória após estabilização. Diferencie heap, GPU dedicada, memória compartilhada, caches e pico de upload. Evite dupla contagem em GPU integrada. Verifique listeners, pools sem limite, buffers em voo e descarte de recursos usados por outras cenas.
- **GPU cara.** Isole resolução, PBR, transparência, sombras, geometria, pós, reflexos e cópias. Em cenários densos faça o teste com a população e animação reais. Quando CPU e GPU estiverem abaixo do orçamento, investigue apresentação, bloqueios e cap antes de reduzir qualidade.

## Evidência mínima por mudança

Registre cenário, hipótese, alteração única, medição A e B, intervalo de variação, piores frames, imagem ou sequência de referência, custo de memória, efeitos colaterais e forma de desfazer. Para uma meta de 120 FPS, mostre a porcentagem de quadros acima de 8,33 ms em cada cenário. Não extrapole um lote sem apresentação para um monitor real.
