---
name: blender-fine-tuning
description: Inspecionar e ajustar modelos 3D existentes com Blender local, corrigir pesos, poses, retargeting, arma e capa, ou validar animações no jogo. Em pedidos de análise, limite-se ao diagnóstico. Para instalação use blender-local-setup.
metadata:
  version: "1.0.0"
---

# Ajustes finos no Blender

Preserve o original e a cena aberta. Nunca crie um modelo do zero no Blender. Se o pedido for apenas uma análise, explique as alternativas sem editar o modelo ou o jogo.

## Antes de intervir

- Identifique o arquivo realmente carregado, variante, rig, clipe, instante e câmera. Confira Blender local, complemento, MCP do cliente atual e uma leitura da cena com get_scene_info. Se faltar algo, sugira $blender-local-setup. Se só faltar abrir o aplicativo, sugira o atalho Blender MCP local. Prossiga com verificações independentes. Um lote em segundo plano não prova que o MCP funciona.
- Prefira o MCP local para inspecionar e editar uma cópia isolada quando disponível. Um editor por cópia. Em lote, use uma instância separada com execução automática desativada. A inspeção de um GLB local dispensa login e geração em nuvem.
- Registre hash, escala, eixos, materiais, articulações, clipes, duração e origem dos movimentos. Capture frente, perfil e três quartos antes e depois no mesmo enquadramento, incluindo os quadros vizinhos à falha. Confira slots da armadura e acessórios, trilhas NLA e taxa de quadros.

## Escolher a intervenção

1. Compare repouso, ação no Blender, GLB reimportado e reprodução no motor. Se só a mudança de direção no jogo causa um salto, corrija o controlador conforme [locomoção no motor](references/locomotion.md). Não grave um giro na animação para compensar a entrada.
2. Para postura e pés, confira pose de referência, eixos locais, unidades, matrizes inversas de repouso e rotação herdada. Faça a correção mínima na cadeia. Preserve a altura legítima de salto e queda. Na esquiva, inspecione preparação, contato, inversão e recuperação. Confira se o jogo aplica deslocamento ou rotação em duplicidade.
3. Para picos, compare extensão absoluta e relativa das arestas na escala do jogo. Meça clipes inteiros e poses de esforço como avanço profundo e golpe em torção. Localize o pior quadro e a região antes de suavizar pesos vizinhos. Preserve peças rígidas, superfícies independentes, UVs e normais. Normalize e respeite o limite de influências do motor. Repita a medição nas costuras.
4. Para punho, capa e colisões consulte [acessórios](references/accessories.md). Uma alteração no esqueleto exige conferir todos os clipes e consumidores que compartilham a malha. Prefira uma variante separada quando houver uma referência aprovada.

## Verificar e entregar

Exporte com outro nome e reimporte em cena limpa. Compare inventário, escala, postura, transformações dos acessórios, piso por fase, transições e deformações no motor. Teste extremos e interpolação entre chaves. Em durações diferentes compare o mesmo instante relativo e os eventos de contato. Aguarde cena e texturas prontas antes de capturar e descarte imagens vazias. Evite deixar o painel de captura automática aberto em lotes. Preserve as permissões do usuário.

Registre versões, hashes, comandos, medições, imagens e tentativas descartadas. Separe testes automatizados, parecer visual e aceite manual do jogador. Só substitua o derivado quando autorizado e com retorno à cópia anterior disponível. Declare lacunas e forneça uma rota para repetir no jogo.
