---
name: glb-asset-pipeline
description: Preparar e otimizar GLB e glTF em jogos, de qualquer DCC ou gerador. Use para retopologia, bake, LOD, instâncias, materiais PBR, texturas e validação de entrega.
metadata:
  version: "1.0.1"
---

# Pipeline de modelos GLB e glTF

## Definir o orçamento por uso

1. Descubra motor, importador, origem, unidades, alvos, câmera, campo de visão, resolução, quantidade simultânea, interatividade, animação, sombras e plataformas offline. Comece por um exemplar de cada classe visual. Preserve fontes, rigs e arquivos aprovados. Nenhum serviço de IA é necessário para inspecionar um arquivo local.
2. Compare o inventário de origem, conteúdo efetivamente carregado e quadro capturado. Quando disponível, use o inventário de `game-render-performance` ou outra ferramenta já instalada. Liste cenas, instâncias, vértices após costuras, triângulos, modos de primitivas, materiais, dupla face, transparência, extensões, nós, skins, morphs, animações, mapas, mipmaps e bytes. Confirme recursos externos e URIs relativos. Um arquivo GLB pode depender de outros arquivos.
3. Ordene pelo custo de todas as cópias visíveis em todas as passagens. Um objeto de 20 mil triângulos com dez instâncias pode enviar 200 mil triângulos somente na cor. Instanciar reduz submissões de CPU, mas ainda há custo de vértices e fragmentos. Compare agrupamento por região e material, descarte e seleção de LOD. Preserve portas, partes móveis, interação e colisores simples.
4. Proponha alvos pelo erro tolerável em pixels, importância e orçamento medido. Mostre trade-offs antes de variantes com perda. Use derivados em pasta própria identificados por hash, versão de ferramentas, opções e alvo. Evite reaplicar simplificação a cada build. Regere a partir da fonte quando mudar a política.

## Escolher a transformação

| Evidência | Candidato | Validação |
| --- | --- | --- |
| Custo de vértices distante | LOD por cobertura e simplificação com erro limitado | Contornos, sombra, transição e custo de buffers residentes |
| Fragmentos caros | Menos sobreposição, materiais compatíveis, descarte de costas em sólidos | Vidros, interiores, folhas, escala espelhada, camadas e reflexos |
| Muitas chamadas | Instâncias ou união local de malhas estáticas | Granularidade de culling, lightmap, picking, física e animação |
| Pico de memória | Reuso de mapas, resolução por densidade e compressão GPU | Formato transcodificado, upload, pico temporário e retenção |
| Download caro | Testar compressão de arquivo, Meshopt ou Draco se suportado | Tempo total até o controle, custo de decode, fallback e extensões |

Leia [geometria e texturas](references/producao.md) antes de gerar derivados. Um ganho no arquivo não garante ganho de GPU.

## Promover o derivado

Valide a estrutura com ferramenta glTF disponível e importe no motor real. Exercite câmera perto e longe, rotação, troca de sala, carga fria e quente, quantidade máxima de cópias, iluminação móvel e pior pose. Compare resolução, materiais e transições sob condições idênticas. Registre bytes, contagens reais, memória, tempos p50/p95/p99, defeitos e rollback por variante. Se o gizmo, escala, rig ou visual mudar, mantenha o original até corrigir. Preserve IDs lógicos e atualize hashes, dependências e build só para derivados aprovados. Teste o artefato final sem o diretório de origem.
