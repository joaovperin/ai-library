# O que pré-calcular

## Inventário por contribuição

Para cada luz, registre mobilidade, alcance, espectro, frequência de mudança, sombra, objetos que a bloqueiam e receptores. Classifique separadamente a geometria, a superfície e a fonte. Considere portas, objetos destrutíveis, dia e noite e emissivos animados. Escolha o método pelo componente que permanece válido durante o jogo.

- Uma difusa hemisférica constante por face plana pode ser armazenada em RGB linear por vértice. Transforme a normal pela inversa transposta e normalize. Recalcule quando mudar a transformação, a normal ou a luz. Compare o custo de ler e interpolar mais atributos com o cálculo original.
- Para lightmaps, preserve UVs de material, gere UVs de iluminação sem sobreposição acidental e margens dimensionadas para mipmaps. Distribua densidade pela distância e importância. Verifique vazamentos em cantos finos, módulos repetidos e portas. Aumente amostras apenas depois de separar ruído, erro de UV e baixa resolução. Teste compressão em gradientes escuros.
- Para personagens e objetos móveis use sondas de irradiância ou outra solução dinâmica suportada. Amostre os dois lados de divisórias, escadas, elevadores e mudanças de altura. Inspecione interpolação e continuidade espacial. Em materiais brilhantes, mantenha uma solução de reflexo dependente da vista.
- Em iluminação mista, registre qual parcela direta, indireta, oclusão e sombra já está no bake. Desligue cada contribuição em diagnóstico para detectar dupla contagem. Evite imprimir sombras móveis e reflexos no albedo. Valide cenários de alteração da iluminação em execução.
- Identifique a versão da cena, transformações, materiais, configurações do bake e ferramentas. Invalide derivados após mudanças relevantes. Empacote e carregue os dados certos por setor. Teste o primeiro quadro após streaming e o descarte do setor anterior.

## Sombras

1. Capture o custo por luz e cascata, inclusive as seis direções quando houver cubemap. Filtre por frustum da luz e influência nos receptores. Um caster atrás da câmera pode estar iluminado e projetar sombra dentro do quadro.
2. Teste espaços internos, folhagem, personagem em chão inclinado e escala extrema. Ajuste bias em unidades coerentes com projeção e tamanho do texel. Observe acne, sombra flutuante, perda de contato e cintilação em movimento. Estabilize cascatas quando a projeção permitir.
3. Reutilize mapas somente enquanto luz, transformação, projeção e casters relevantes permanecerem válidos. Invalide com animação, vento, troca de LOD, deslocamento, mudança de máscara, streaming ou alteração de cascata. Um atlas menor pode aumentar repacks e cópias.
4. Valide separadamente sombra de contato, oclusão ambiente, sombra filtrada e iluminação direta. Uma melhora de tempo ao remover um passe só identifica uma hipótese. Para aceitar o resultado compare a mesma sequência completa, inclusive o movimento das bordas.
