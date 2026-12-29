---
name: game-lighting-pbr
description: Diagnosticar e otimizar iluminação, sombras, reflexos e materiais PBR em jogos 3D. Use para baking, variantes de shaders, custo de luzes e fidelidade visual em tempo real.
metadata:
  version: "1.0.0"
---

# Iluminação, PBR e sombras

## Estabelecer referências

1. Descubra motor, versão, caminho de renderização, plataforma e orçamento por quadro. Localize os arquivos que definem a iluminação em execução, inclusive volumes, scripts, importadores e variantes de qualidade. Proteja o trabalho existente. Fixe exposição, tempo, câmera, clima, semente e posição de atores em uma cópia para diagnóstico. Repita ao final com a simulação ativa.
2. Combine cenas de prova com o jogo real. Inclua superfície fosca, metal, vidro, vegetação recortada, personagem, emissivo, interior escuro, exterior claro e passagem entre ambientes conforme o conteúdo. Identifique a luz que orienta a navegação, o contraste de inimigos e interações, o tom de pele e os reflexos que fazem o material parecer correto. Registre quais mudanças seriam regressão mesmo com mais FPS.
3. Capture tempos GPU por passagem e trabalho da CPU na submissão. Varie separadamente sombras, luzes locais, reflexos, materiais simples e resolução. Inclua custo de gerar os mapas e de amostrá-los. Se retirar um recurso mudar a exposição, mantenha uma referência de exposição fixa e não use a imagem do ensaio como padrão de qualidade.

## Escolher o caminho de iluminação

| Evidência | Primeiro experimento | Risco a verificar |
| --- | --- | --- |
| Muitas luzes cobrindo pouca tela | Interseção conservadora por malha, setor, tile ou cluster conforme o motor | Estouro de listas, objetos grandes, transparências, câmera no limite |
| GPU cara em área uniforme | Especializar materiais por invariantes e remover amostras redundantes | Variantes excessivas, normal map, anisotropia, especular tintado |
| CPU cara ao alternar luz | Estabilizar variantes, listas e recursos com histerese | Custo de slots vazios e transições visíveis |
| Geometria estática muito iluminada | Comparar lightmaps, probes ou iluminação por vértice | UVs, memória, vazamento nas portas, luz dinâmica duplicada |
| Mapa de sombra dominante | Separar casters estáticos e móveis, medir resolução e atualização por luz | Penumbra, popping, objetos fora da câmera que projetam sombra |
| Reflexos caros | Comparar sondas locais, cache, SSR e fallback fora de tela | Superfícies rugosas, objetos móveis, desoclusão, mudança de sala |

Consulte [baking e sombras](references/bake.md) para definir o que pode ser pré-calculado. Em forward, meça sobreposição por fragmento. Em deferred, registre custo e tráfego do G-buffer e quais objetos continuam em forward. Em renderização híbrida, inclua construção das estruturas de aceleração, raios, denoising e histórico. Em GPU móvel, valide carga e armazenamento dos attachments e comportamento térmico no aparelho.

## Especializar PBR com segurança

- Inspecione o shader compilado e o material efetivo. Compare o número real de texturas, samplers, luzes, constantes e interpolações com os limites do dispositivo. Depois de importar modelos, confira se a engine alterou esses limites. Orce variações de programa, tamanho do cache e custo de compilação junto com o ganho por pixel.
- Teste escalar a refletância de Fresnel apenas quando os canais coincidirem e a variante não contiver metal, textura de refletância colorida ou camadas que alterem o resultado. Preserve o espectro da luz, a distribuição de microfacetas, a visibilidade e a conservação de energia. Uma superfície plana com normal map pode variar por pixel.
- Antes de descartar uma luz por distância, cone ou normal, verifique a equação de atenuação, a contribuição especular, transmissão, dupla face e subsurface scattering. Um raio declarado pode ser apenas uma heurística. Não extrapole cortes de uma lei linear para uma luz física sem limite.
- Só reutilize uma amostra de oclusão, rugosidade e metalicidade se textura, UV, transformação, sampler, mip, interpretação de cor e canais coincidirem. Preserve a força da oclusão e a separação entre iluminação direta e indireta.
- Para mudanças de shader, use pontos de extensão suportados. Se depender de includes de uma versão, detecte incompatibilidade e mantenha o caminho padrão. Teste shaders gerados em backends reais, com e sem recursos opcionais, e aqueça as variantes durante o carregamento.

## Aceitação

Compare antes e depois em valores lineares HDR e após o mapeamento de tons quando possível. Observe penumbra em movimento, iluminação rasante, mudanças de exposição, brilho especular, costuras, vazamentos e leitura da cena. Registre custo por passagem, pico de memória, variantes, erros de compilação, plataforma, ganho, perda e forma de reverter. Rejeite uma especialização cuja vantagem não sobreviva às repetições ou que altere a direção de arte sem aprovação.
