---
name: comfyui-local
description: "Usar ComfyUI 100% local e gratuito via HTTP (scripts Python, sem MCP e sem nós Partner API/nuvem) para criar e validar assets de jogos com workflows prontos e testados (Arquitetura Híbrida: Opção A Humanoides e Opção B Universal/Criaturas) e guardrails estritos de licença comercial."
permissions:
  - env
  - file_read
  - file_write
metadata:
  version: "1.4.3"
---

# ComfyUI para produção de jogos (100% Local · 0 Créditos)

## Escopo dos scripts locais

A declaração de capacidades documenta o que os scripts usam. Preserve as confirmações do cliente. Leia apenas os arquivos do projeto, os modelos e as configurações necessárias. Restrinja a escrita a entradas e saídas do ComfyUI, resultados, metadados e logs da tarefa. Os scripts usam LOCALAPPDATA, COMFY_ROOT e MIA_MODELS_PATH para localizar a instalação e ajustam MIA_MODELS_PATH e KMP_DUPLICATE_LIB_OK no processo de inferência. Não registre segredos. A comunicação do cliente HTTP externo a este pacote deve permanecer no ComfyUI local.

## Antes de planejar um modelo 3D

Confira o Blender local e o MCP dele separadamente. Teste uma leitura da cena sem modificá-la. Se faltar o aplicativo, complemento ou conexão, sugira usar $blender-local-setup para instalar ou configurar apenas o que falta. Se já estiver configurado, sugira abrir o atalho Blender MCP local e repita a leitura. Para ajustes, inspecione a malha por nome e valide a mesma pose na exportação final. Não instale nem altere configurações sem autorização. Continue as etapas independentes e use a linha de comando local para lotes reproduzíveis quando adequada.

Nunca use Blender para criar um modelo do zero. Prefira o MCP local para ajustes finos em modelos existentes quando a inspeção justificar. Agentes autorizados podem ajudar na revisão, com um único editor por cena. Preserve a cena aberta, trabalhe em uma cópia isolada e compare antes e depois no motor. Registre o defeito, o ajuste e o resultado.

Para animações geradas localmente sem créditos, compare vídeo, frente, perfil, três quartos e pés em vários instantes. Confira rig em movimento, pose de referência, piso, saltos e deformações no GLB reimportado. Teste repouso, marcha, sprint e golpe antes do lote. Se a postura falhar mesmo com métricas aprovadas, corrija e repita. Guarde capturas do jogo e resultados por versão antes da entrega. Inclua esquiva, mão na arma, capa e poses extremas. Uma aprovação numérica não substitui a revisão visual. Ao reutilizar scripts, confira antes as dependências no projeto de destino.

Os exemplos usam uma personagem genérica. Adapte os nomes de entrada, os prompts e o caminho do Blender ao projeto local antes da execução. Workflows pagos do Meshy ficam fora desta skill. Os scripts de captura dependem do cliente comfy_client e do catálogo animation_map do projeto de destino.

Para ajustes de um modelo existente, use $blender-fine-tuning. Confira a malha reimportada, inclusive a capa em poses extremas. Ao integrar clipes, implemente no código a suavização do giro visual pelo arco curto apenas na locomoção livre, com tempo de quadro e sem reiniciar a passada por tecla. Em ataque, habilidade, esquiva, dano e mira travada, alinhe imediatamente ao alvo real. Teste inversões e interrupções sem alterar física, câmera ou hitboxes.

## Identificar a instalação e regra estrita de localidade

1. A integração com o ComfyUI é **100% local, offline e gratuita (0 créditos)** via endpoints HTTP (`http://127.0.0.1:8188`: `/system_stats`, `/queue`, `/object_info`, `/upload/image`, `/prompt`, `/history`, `/view`, `/free`) usando scripts Python (`urllib`, biblioteca padrão), **sem depender de servidor MCP do ComfyUI e proibindo expressamente nós Partner API pagos em nuvem (`api_node: true`, como `Meshy*Node`, `Tripo*Node` no ComfyUI, `Kling*`, etc.)**.
2. Consulte disponibilidade, fila, modelos instalados e classes de nós (`/object_info`) em modo de leitura. Verifique sempre a **licença comercial** antes de escolher modelos ou datasets.
3. Antes de baixar ou instalar modelos ou nós ausentes, informe função, origem, licença comercial, custo de disco e VRAM, compatibilidade e alternativa, e **solicite autorização explícita ao usuário**. Não reinicie um servidor ocupado.
4. Consulte [execução e recuperação](references/execucao.md) para editar cópias, acompanhar tarefas, liberar VRAM (`POST /free`) entre famílias de modelos e recuperar lotes. Valide um exemplar antes de multiplicar a produção.

## Escolha da Abordagem de Rig & Animação (Pergunte SEMPRE ao usuário)

Quando a tarefa envolver rig ou animação 3D a partir de vídeo no ComfyUI, **explique as opções em linguagem simples (para usuários leigos) e pergunte qual usar**, deixando claros os **prós, contras e limitações de licença comercial**:

| Opção | Para que serve (em linguagem simples) | Prós | Contras | Licença para vender o jogo |
| --- | --- | --- | --- | --- |
| **Opção A — Humanoides Rápida & Nativa** (`TRELLIS.2/Pixal3D` + `MIA` + `SAM 3D Body` nativo + Blender headless) | Personagens humanos, cavaleiros, NPCs, chefes humanoides e criaturas bípedes estilizadas. | Muito rápida (~14s/clipe), já usa nós nativos do ComfyUI, exporta 22+ clipes em 1 GLB compacto (~8 MB), zero compilação CUDA. | Funciona **apenas em humanoides** (não serve para lobos, insetos, dragões ou monstros de 4+ patas). | **Verifique as licenças das versões usadas antes de distribuir.** TRELLIS.2 (MIT), Pixal3D nativo (MIT), MIA (MIT), SAM 3D Body/MHR (Meta SAM License, sem SMPL). |
| **Opção B — Universal para Monstros & Esqueletos Arbitrários** (`TRELLIS.2/Pixal3D` + `UniRig` universal + `MoCapAnything V2`) | Monstros quadrúpedes (lobos), insetoides, dragões, demônios ou qualquer esqueleto fora do padrão humano. | Captura movimento direto para **qualquer esqueleto** (humanoide ou monstro), já inclui `in_place`, `foot_lock` e export direto em GLB/FBX/BVH. | Mais lenta na primeira preparação do personagem (5–15 min/personagem no `MCAPrepareRig`) e requer revisão visual de orientação frontal (`front_view`). | **MIT no código e pesos — COM AVISO JURÍDICO:** código/pesos são MIT e modelos auxiliares são MIT/Apache-2.0 (`BiRefNet`, `DINOv2`, `SAM2`, `T5`, sem RMBG-1.4), **porém** os pesos V2 foram treinados incluindo dados do *Truebones Zoo* e os autores ainda discutem a licença do dataset de treino (`phongdaot/MocapAnything#35`). **Verifique essa issue antes de lançar jogo comercial** e nunca redistribua clipes de exemplo/datasets demo. |
| **Arquitetura Híbrida (Recomendada)** | Jogos com humanos + monstros jogáveis. | Usa **Opção A** nos humanoides (máxima velocidade e licença limpa), **Opção B** nos monstros não-humanoides e **código/shader procedural** em criaturas amorfas (slimes/wisps). | Requer manter os dois pares de workflows instalados (ambos 100% locais e gratuitos). | Combina licença limpa na Opção A com o aviso transparente da Opção B apenas onde ela for usada. |

### Modelos e nós PROIBIDOS / RESTRITOS para jogo comercial (nunca usar sem aviso jurídico explícito)

- **`Hunyuan3D-2 / 2mv / 2.1 / Paint` (Tencent Community License):** **PROÍBE uso e distribuição comercial na União Europeia, Reino Unido e Coreia do Sul.** Não use em jogos destinados à venda global; prefira `TRELLIS.2` ou `Pixal3D` (single ou multiview).
- **`GVHMR + SMPL / SMPL-X` (`ComfyUI-MotionCapture`, `ComfyUI-Video2MotionCapture`):** **PROÍBE jogos comerciais** (PRL v1.0 / MPI SMPL exigem licença comercial paga separada da Meshcapade).
- **`BRIA RMBG-1.4`:** somente uso não-comercial. Use sempre `BiRefNet` (MIT).
- **`HY-Motion 1.0` (Tencent):** exige atribuição obrigatória e checagem jurídica de cláusulas territoriais/MAU antes de uso comercial.
- **Nós Partner API (`api_node: true` como `Meshy*Node`, `Tripo*Node` no ComfyUI):** consomem créditos em nuvem; proibidos nesta skill local.

## Workflows testados disponíveis no leque (100% Locais · 0 Créditos)

A pasta `workflows/` desta skill reúne os fluxos validados (sempre copie para a pasta do projeto antes de editar). Consulte [catálogo de workflows e capacidades](references/workflows.md) para detalhes:

- **`workflows/01_reference_image_krea2.api.json`** — *Texto para imagem de referência (Krea 2 Turbo).* Gera imagens limpas 1:1 (1 MP) com prompt verbatim, ideal para A-pose de personagens e props.
- **`workflows/02_animation_video_minimax_h3_r2v.api.json` / `.ui.json`** — *Referência para vídeo consistente (MiniMax H3 Ref2V, 20 steps).* Gera clipes curtos (≤ 5 s, 24 FPS, 640×640) ancorados em `<Picture 1>` com câmera fixa.
- **`workflows/03_3d_model_pixal3d_trellis2_game_ready.api.json`** — *Imagem única para GLB game-ready PBR 2K (Pixal3D / TRELLIS.2 INT8, MIT).* Remesh, decimação configurável (`<= 30k` herói, `<= 15k` monstro comum), UV unwrap e bake PBR 2K nativos.
- **`workflows/03b_3d_model_pixal3d_multiview_game_ready.api.json`** — *Multivistas (Frente/Esquerda/Costas/Direita) para GLB game-ready PBR 2K (`pixal3d_multiview_int8_convrot`).* Ideal para protagonistas e chefes com detalhes nas costas/armadura assimétrica.
- **Opção A (Humanoides Rápida & Nativa):**
  - **`workflows/04a_optionA_autorig_mia_humanoid.api.json`** — Auto-rig humanoide Mixamo (`Make-It-Animatable`, MIT) + script `scripts/run_local_mia_autorig.py`.
  - **`workflows/05a_optionA_video_to_motion_sam3d_body.api.json`** — Video-to-BVH nativo (`SAM 3D Body` Meta SAM License) + `scripts/run_local_video_to_bvh.py` + retarget headless `scripts/retarget_bvh_to_glb_blender.py` (gera GLBs individuais + GLB multi-clipe WebP).
- **Opção B (Universal para Monstros / Quadrúpedes / Esqueletos Arbitrários):**
  - **`workflows/04b_optionB_autorig_unirig_universal.api.json`** — Auto-rig universal (`UniRig` SIGGRAPH 2025, MIT) para quadrúpedes, insetoides, chefes bestiais e humanoides.
  - **`workflows/05b_optionB_video_to_motion_mocapanything_v2.api.json`** — Video-to-Motion agnóstico de esqueleto (`ComfyUI-MoCapAnything-V2`, MIT com aviso de dataset Truebones) gerando GLB/FBX/BVH direto no esqueleto alvo.

## Criar novos workflows quando necessário

Quando nenhum workflow pronto atender ao pedido, **é possível criar novos workflows sob medida** (`.api.json` / `.ui.json`):

1. Consulte primeiro `/object_info` e os modelos em disco (`diffusion_models`, `checkpoints`, `detection`, `mia`, `unirig`, `mocapanything`, `loras`, `vae`, `text_encoders`, `clip_vision`).
2. Nunca insira nós `api_node: true` nem modelos com licença incompatível com venda comercial sem alerta explícito.
3. Se faltar algum checkpoint ou custom node, **pare e solicite autorização ao usuário** informando tamanho, VRAM e licença.
4. Valide 1 execução piloto antes de rodar em lote.

## Entrega

Separe originais, protótipos e derivados de produção. Entregue lista por asset com opção escolhida (A/B/Híbrida), versão do workflow, modelos usados, licenças aplicáveis, caminhos relativos, hashes SHA-256, contagem de triângulos e resolução de textura (respeitando limites do projeto, ex.: `<= 2048 px` em WebGL/Babylon.js).
