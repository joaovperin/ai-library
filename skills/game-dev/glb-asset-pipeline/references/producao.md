# Da malha editável à entrega

## Topologia, UV e bake

- Use quads para loops e deformações quando úteis. O [glTF](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html#mesh-primitive-mode) representa superfícies com triângulos. Um quad convencional gera dois. Para contagem, distinga listas de triângulos, faixas e leques, índices e primitivas sem índices. Costuras, normais duras e limites de materiais multiplicam vértices.
- Preserve escala, eixos, pivô, encaixes e peças funcionais. Simplifique planos e densidade excessiva em áreas pouco visíveis. Preserve a curva que define o perfil, vazios, juntas e peças finas. Avalie vista lateral e sombra antes de substituir geometria por relevo. Configure colisão e sockets separadamente.
- Faça retopologia nas regiões críticas. Fixe as diagonais, UVs, normais e base tangente do destino antes de projetar detalhe da malha densa. Valide cage, padding, ilhas espelhadas, orientação do canal verde e costuras sob luz rasante. Separe a oclusão do albedo. Refaça o bake se mudar triangulação ou UV.
- Em modelos articulados, meça o erro em poses extremas, expressões e movimento. Preserve ordem dos atributos vinculados, pesos normalizados, morphs, bind pose e animações. Use ferramenta compatível com essas estruturas ou mantenha o original. Não solde posições coincidentes que representem descontinuidades de sombreamento ou pele.

## Seleção de detalhe

Em perspectiva, longe da câmera, aproxime o diâmetro em pixels por altura interna × raio em espaço de mundo dividido por profundidade no eixo da câmera × tangente de metade do campo vertical, com o produto inteiro no denominador. Para perspectiva próxima, projeção assimétrica ou ortográfica, projete limites na tela. Aplique escala e redimensionamento. Use o olho mais exigente em estéreo.

Parta do nível de referência, experimente dois níveis mais leves e observe a primeira distância onde a diferença se torna perceptível. Teste a travessia nos dois sentidos. Use histerese se houver oscilação e avalie custo de transições simultâneas. Meça no passe de sombra e reflexo com suas próprias projeções. Compartilhe atributos quando índices bastarem. Quando a memória dominar, compare malhas compactas com remoção de vértices não referenciados e streaming.

Gere os índices de cada variante após sua reordenação final. Valide assinatura do arquivo fonte, faixa dos índices, tipo aceito pelo backend, correspondência de primitivas e contagem de atributos. Um pacote derivado de outra plataforma pode apontar para vértices diferentes. Um fallback conservador mantém a malha próxima.

## Cache de vértices

Antes de reduzir mais a malha, compare a ordem original dos triângulos opacos com uma ordem que agrupe faces vizinhas após a simplificação de cada LOD. Verifique primeiro se o importador já faz isso. Preserve os limites de cada primitiva. Evite alterar a ordem de transparências e de superfícies coplanares cuja sobreposição seja intencional.

Se vários níveis compartilham atributos, reverta a renumeração de vértices do otimizador nos índices ou remapeie todos os fluxos em conjunto. Compare os trios orientados com multiplicidade, inclusive índices esparsos e costuras. Verifique a largura dos índices. Repita o percurso em ordem A/B/B/A com câmera fixa e em movimento. Registre tempo de GPU, tamanho final e diferenças por pixel. Descarte a mudança se provocar cintilação ou regressão de custo no alvo.

## Materiais e memória

Confirme se um objeto realmente é fechado e opaco. Arestas pareadas e volume orientado positivo do conjunto não garantem orientação de cada componente. Verifique normais, interiores e transformações com determinante negativo antes de ativar descarte de costas. Teste superfícies finas de ambos os lados.

Preserve sRGB para cores e emissivo de acordo com o importador. Normais, oclusão, rugosidade e metalicidade são dados lineares. Confira swizzles, inversão de glossiness, UV e força da oclusão. Só reutilize uma única leitura se os canais, sampler, UV, transformações e filtragem coincidirem. Compare atlas com arrays e materiais compartilhados, incluindo sangramento nos mipmaps.

Estime RGBA8 como largura × altura × 4 por nível. Para blocos comprimidos arredonde dimensões para blocos inteiros por mip. Teste KTX2/Basis com transcodificador e formatos presentes no alvo. Compare UASTC e ETC1S conforme o conteúdo, especialmente em normais, alpha recortado, gradientes e brilho. Inspecione o formato realmente residente, inclusive fallback descomprimido. Registre custo de download, CPU, buffers temporários, GPU e qualidade em movimento.
