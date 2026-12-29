---
name: game-post-processing
description: Otimizar pós-processamento, HDR, antialiasing e reconstrução temporal em jogos. Use para reduzir passes e tráfego de memória preservando nitidez, cor e estabilidade em movimento.
metadata:
  version: "1.0.1"
---

# Pós-processamento e qualidade visual

## Mapear o quadro entregue

Capture um quadro de produção e desenhe a cadeia real desde a cor da cena até a apresentação. Identifique motor, backend, proporção, resolução interna e de saída, escala dinâmica, espaço de cor de entrada e saída, HDR do monitor, MSAA, resolve, capturas extras e HUD. Compare o custo com a cadeia desativada somente em diagnóstico.

| Registrar por passagem | Pergunta que muda a implementação |
| --- | --- |
| Leituras, escritas, dimensões, formato e amostras | Quantos bytes ficam residentes e quantas viagens à memória há? |
| Dependências espaciais, vizinhos, derivadas e deslocamentos | É possível fundir o cálculo sem multiplicar a amostragem? |
| Histórico, exposição, jitter, máscara, profundidade e vetores | Qual evento invalida o histórico? |
| Cor, alpha, ordem, valores negativos e fora de 0–1 | Onde ocorre clipping, perda de transparência ou conversão duplicada? |
| Tempo de GPU, CPU e contadores de banda disponíveis | O ganho é persistente em cada classe de dispositivo? |

Para uma superfície sem compressão estime largura × altura × bytes por pixel × amostras × número de cópias. Inclua históricos, profundidade e buffers temporários vivos ao mesmo tempo. Diferencie essa estimativa de tráfego real com cache e compressão. Um alvo 3840 × 2160 RGBA16F ocupa cerca de 63,3 MiB por cópia sem mipmaps.

## Decidir pelo perfil

1. Corrija primeiro passes executados duas vezes, clears redundantes com cobertura total comprovada, cópias integrais, alvos não liberados e redimensionamento por quadro. Reutilize só buffers de vida útil disjunta e formato compatível. Em GPU por blocos observe resolves e operações de carga e armazenamento.
2. Combine operações locais na ordem artística original. Exemplo possível em HDR linear com bloom aditivo, exposição, tone mapping e grão. Preserve o domínio em que cada operação foi calibrada. Não antecipe o tone mapping para antes de somar luz. Confira que a troca não altera a entrada de FXAA ou a composição do HUD.
3. Em leitura ponto a ponto com dimensões, orientação e centro de pixel idênticos, teste acesso direto ao texel. Conserve filtragem em distorções, blur, upscaling, subpixel e amostras fora da grade. Recalcule offsets na resolução da entrada de cada passe. Compare pixels nas bordas e depois de resize. Reduzir precisão de HDR exige comparar highlights, alpha, negativos e banding.
4. Para bloom e profundidade de campo, compare pirâmide, filtro separável, raio aparente e estabilização de brilhos pequenos. Em SSAO e reflexos, verifique vazamentos em descontinuidades, bordas e oclusores fora do campo. Rejeite uma fusão que faça uma transformação cara para cada amostra de um filtro.
5. Para TAA ou reconstrução temporal, verifique vetores de câmera, deformação, vegetação e objetos móveis. Confira sinal, unidade, jitter e escala. Teste superfícies transparentes, partículas e desoclusões. Reinicie histórico em cortes, teleporte e mudanças incompatíveis de resolução. Teste cenas paradas e movimento rápido. Meça latência de entrada e reporte separadamente quadros simulados, reconstruídos, gerados e apresentados.
6. Se o gargalo for resolução, apresente escalas e reconstruções como opções com custo visual explícito. Preserve texto e mira em resolução de saída. Se a meta exigir mais velocidade que a remoção integral do pós poderia entregar, investigue o passe principal, geometria e simulação.

## Aprovação visual e técnica

Faça séries A/B intercaladas em uma rota de câmera determinística. Compare imagem sem compressão com mesma semente e exposição, depois sequências com toda a animação. Informe exclusões como HUD, resolução e transformação de cor. Registre erro médio, pior região e distribuição, revisando as diferenças ampliadas. Em efeitos estocásticos compare também a distribuição temporal. Um erro médio pequeno pode ocultar um halo.

Examine silhueta contra céu claro, linhas finas, texto legível, objeto emissivo, penumbra, pele, reflexos, movimento lateral, borda da tela e mudança de exposição. Valide ativação e desativação em jogo, janela redimensionada, HDR/SDR e backend alternativo quando disponíveis. Entregue ganho em ms, memória e regressões por cenário. Preserve fallback e reverta opções que reduzam a qualidade acordada.
