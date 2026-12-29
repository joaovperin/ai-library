---
name: character-animation-generation
metadata:
  version: "1.3.1"
description: "Pipeline autônomo de geração de personagem/monstro 3D com animações Triple-AAA 100% local no ComfyUI via HTTP (Arquitetura Híbrida: Opção A Humanoides com MIA + SAM 3D Body + Blender headless; Opção B Universal para Criaturas com UniRig + MoCapAnything V2; 0 créditos) com guia para usuários leigos, auditoria de licenças comerciais e Tripo3D MCP opcional sob guardrail de créditos."
---

# Geração de Personagem com Animação (Pipeline AAA)

## Antes de planejar um modelo 3D

Se usar o MCP do Tripo, confira a sessão logo no início com uma leitura gratuita de um modelo próprio ou da lista de presets. Se o serviço faltar ou exigir autenticação, peça imediatamente a conexão e o login oficial no cliente atual. Nunca peça tokens. Repita a leitura após a confirmação. Agentes e clientes podem ter sessões distintas. Recupere tarefas pelo ID sem repetir submissões pagas. Login não autoriza gastos. Dispense login para trabalho exclusivamente local.

Confira o Blender local e o MCP dele separadamente. Teste uma leitura da cena sem modificá-la. Se faltar o aplicativo, complemento ou conexão, sugira usar $blender-local-setup para instalar ou configurar apenas o que falta. Se já estiver configurado, sugira abrir o atalho Blender MCP local e repita a leitura. Para ajustes, inspecione a malha por nome e valide a mesma pose na exportação final. Não instale nem altere configurações sem autorização. Continue as etapas independentes e use a linha de comando local para lotes reproduzíveis quando adequada.

Nunca use Blender para criar um modelo do zero. Prefira o MCP local para ajustes finos em modelos existentes quando a inspeção justificar. Agentes autorizados podem ajudar na revisão, com um único editor por cena. Preserve a cena aberta, trabalhe em uma cópia isolada e compare antes e depois no motor. Registre o defeito, o ajuste e o resultado.

Para animações geradas localmente sem créditos, compare vídeo, frente, perfil, três quartos e pés em vários instantes. Confira rig em movimento, pose de referência, piso, saltos e deformações no GLB reimportado. Teste repouso, marcha, sprint e golpe antes do lote. Se a postura falhar mesmo com métricas aprovadas, corrija e repita. Guarde capturas do jogo e resultados por versão antes da entrega. Inclua esquiva, mão na arma, capa e poses extremas. Uma aprovação numérica não substitui a revisão visual. Ao reutilizar scripts, confira antes as dependências no projeto de destino.

Orquestra de ponta a ponta a produção de um personagem 3D jogável com catálogo completo de animações Triple-AAA, mantendo consistência visual extrema entre imagem de referência, vídeos curtos de movimento e modelos 3D.

> **Arquitetura de integração (Híbrida 100% Local · 0 Créditos):** toda a pipeline do **ComfyUI** (imagem de referência, vídeos Ref2V, modelo 3D single ou multiview, auto-rig e video-to-motion) + retargeting no **Blender headless** roda **100% localmente e sem custo de créditos** (sem MCP do ComfyUI e **proibindo nós Partner API pagos `api_node: true`** como `Meshy*Node`). Além do Blender local para ajustes, serviços externos explicitamente conectados e autorizados por MCP (como **Tripo3D** com orçamento de créditos aprovado e **Luno**) usam ferramentas MCP.

Para ajustes de um modelo existente, use $blender-fine-tuning. Confira a malha reimportada, inclusive a capa em poses extremas. Ao integrar clipes, implemente no código a suavização do giro visual pelo arco curto apenas na locomoção livre, com tempo de quadro e sem reiniciar a passada por tecla. Em ataque, habilidade, esquiva, dano e mira travada, alinhe imediatamente ao alvo real. Teste inversões e interrupções sem alterar física, câmera ou hitboxes.

## 1. Coleta mínima antes de executar

Antes de iniciar qualquer geração, peça ao usuário **apenas** os dados essenciais em uma única rodada concisa:

1. **Descrição do personagem e arquétipo:**
   - Prompt/descrição visual detalhada (armadura, roupas, paleta, materiais, proporções, A-pose) e arquétipo de combate/arma (ex.: guerreiro com espada, arqueiro, mago, assassino, criatura).
   - ID estável e pasta de destino no repositório (padrão: `assets-specs/characters/<character_id>/`).
2. **Regime de execução e limite de horário (overnight / timeout):**
   - **Overnight com limite de hora** (informar horário máximo e fuso; aplicar margem de segurança de 30 min para encerramento limpo).
   - **Até concluir tudo** (sem limite fixo de horário, parando apenas ao finalizar ou em bloqueio).
3. **Política de cota e troca de plano (quando rodando no Orca ou com limites de modelo):**
   - Trocar automaticamente de plano/modelo se os créditos/cota acabarem (quando suportado pelo host).
   - Reduzir concorrência ou degradar para modelo econômico mantendo a qualidade dos prompts.
   - Pausar imediatamente salvando `PROGRESS.json` e `animation_map.json` retomáveis.
4. **Orçamento de serviços externos pagos (guardrail de créditos):**
   - **Tripo3D MCP (perguntar SEMPRE logo no início):**
     - Liste os créditos existentes na conta se o MCP conectado expuser ferramenta de saldo (atualmente o Tripo Studio MCP pessoal **não** expõe consulta de saldo — informe isso explicitamente e apresente a tabela de custos base de referência: `image_to_model` HD v3.1 + 2K/PBR/quad ≈ 35 cr; `text_to_model` ≈ 40 cr; `rig_model` ≈ 20 cr; `retarget_model` ≈ 10 cr/clipe; `text_to_motion` ≈ 20 cr; `export_model` = 0 cr).
     - **Pergunte obrigatoriamente qual o orçamento MÁXIMO de créditos permitido para a sessão.**
     - **Tolerância controlada:** o orçamento informado admite margem emergencial de até **15–20%** apenas se for estritamente necessário para concluir um entregável coerente (nunca queime créditos desnecessariamente).
     - **Sem travar o fluxo aguardando resposta:** se o escopo desejado ultrapassar o orçamento inicial (+ margem de 15–20%), **execute primeiro tudo o que couber no orçamento autorizado inicialmente** (priorizando modelo base + rig + animações core e exportação GLB a custo 0); ao concluir essa leva, **informe exatamente quantos créditos adicionais serão necessários para o restante e pergunte quanto o usuário autoriza gastar** — somente após nova autorização gere os itens restantes.
   - **Escolha da Abordagem Local de Rig & Animação (PERGUNTAR SEMPRE ao usuário em linguagem simples para leigos, deixando claros prós, contras e licenças comerciais):**
     - **Opção A — Humanoides Rápida & Nativa (`MIA` + `SAM 3D Body` nativo + Blender headless):** ideal para humanos, guerreiros, NPCs e bosses humanoides. **Prós:** super rápida (~14s/clipe), estável, 22 clipes em 1 GLB (~8 MB), **verificar licenças antes da distribuição** (TRELLIS.2 MIT, Pixal3D MIT, MIA MIT, SAM 3D Body/MHR Meta SAM License sem SMPL). **Contra:** funciona **apenas em humanoides** (não serve para lobos, insetos, dragões).
     - **Opção B — Universal para Criaturas/Monstros (`UniRig` universal + `MoCapAnything V2`):** ideal para quadrúpedes, insetoides, dragões ou esqueletos arbitrários. **Prós:** captura movimento direto para **qualquer esqueleto** com `in_place` e `foot_lock` embutidos. **Contras:** preparação inicial mais lenta (5–15 min por personagem) e **aviso de licença comercial**: código/pesos são MIT e modelos auxiliares são MIT/Apache-2.0 (sem RMBG-1.4), mas os pesos V2 incluíram *Truebones Zoo* no treino e os autores ainda avaliam a questão de dataset (`phongdaot/MocapAnything#35`) — conferir antes de vender o jogo e nunca redistribuir datasets demo.
     - **Arquitetura Híbrida (Recomendada para jogos com humanos + monstros):** usa **Opção A** em humanoides, **Opção B** em monstros não-humanoides e **animação procedural por código** em criaturas amorfas/flutuantes (slimes/wisps).
   - **Proibições de Licença Comercial (alertar sempre):** nunca usar `Hunyuan3D-2/2mv/2.1/Paint` em jogos comerciais globais (proibição territorial na UE, Reino Unido e Coreia do Sul), nunca usar `GVHMR + SMPL/SMPL-X` em jogos comerciais (estritamente não-comercial), nunca usar `RMBG-1.4` (não-comercial) e nunca usar nós `api_node: true` (`Meshy*Node`) no ComfyUI.
5. **Notificação de conclusão:**
   - Enviar notificação pelo **MCP do Luno** (quando conectado), outro canal configurado ou apenas resumo final no chat.

## 2. Gate obrigatório de pré-voo (ANTES de gerar ou editar qualquer arquivo)

Execute todas as checagens abaixo **logo no início**, antes de criar pastas, editar workflows ou disparar qualquer geração. Nunca presuma que um serviço local ou MCP está ativo ou com sessão válida apenas por ter funcionado antes.

| Serviço | Integração | Como verificar (sem gastar créditos) | Critério de OK |
| --- | --- | --- | --- |
| **ComfyUI Local** | **100% HTTP local** (scripts Python em `http://127.0.0.1:8188`, **sem MCP**) | `GET /system_stats`, `/queue`, `/object_info` + conferir modelos instalados (imagem, vídeo Ref2V, 3D) e pasta de workflows base. | HTTP 200, fila acessível, modelos e nós necessários disponíveis. |
| **Rig + Video-to-Motion Local (Opção A / B / Híbrida)** | **100% Local (ComfyUI HTTP + Blender headless, 0 créditos)** | **Opção A:** conferir `SAM3DBody_Loader` (`sam_3d_body_dinov3_bf16.safetensors` em `models/detection/`), `BuildPoseFile`, `ComfyUI-UniRig` (`models/mia/*.pth`) e `blender --version`. **Opção B:** conferir `ComfyUI-UniRig` (`models/unirig/{skeleton,skin}.safetensors`), `ComfyUI-MoCapAnything-V2` (`MCAPrepareRig`, `MCAMocap` + `models/mocapanything/`) e `blender --version`. **Proibido usar `api_node: true` (Meshy) ou modelos com licença comercial restrita.** | Nós e pesos da opção escolhida presentes, licença comercial confirmada com o usuário e Blender CLI acessível. |
| **Tripo3D** | **MCP** | Conferir se o servidor `tripo` está conectado, consultar saldo de créditos se houver ferramenta de saldo exposta pelo MCP (se não houver, informar explicitamente e apresentar tabela de custos de referência) **E** fazer leitura gratuita (`tripo_list_model_assets(page_size=1)` ou `tripo_list_motion_presets(topology="biped")`). **Avaliar validade/duração do token OAuth** frente ao tempo total previsto e confirmar o **teto máximo de créditos da sessão**. | Servidor conectado, leitura retorna sucesso sem `invalid_grant`, sessão/token válido **e** orçamento máximo de créditos aprovado pelo usuário. |
| **Luno (notificação)** | **MCP** | Conferir se o servidor `luno` está conectado e autenticado (e se o token cobre o horário previsto de término da rodada). | Servidor conectado e autenticado (ou dispensado explicitamente). |

### Regra dura de parada e renovação de token no pré-voo

- Se **QUALQUER** serviço solicitado estiver desconectado, sem autenticação, sem modelo/nó necessário, ou com **token OAuth próximo de expirar / sem garantia de duração para a rodada overnight**:
  1. Pause a etapa dependente e prossiga com o trabalho independente autorizado.
  2. Mostre uma tabela clara com o status real de cada serviço (OK vs. Falha/Risco de expiração + erro exato).
  3. Peça login oficial apenas para o serviço necessário. Nunca peça credenciais no chat.
- **Ordem estratégica para tokens OAuth voláteis:** quando o Tripo3D estiver aprovado no pré-voo, submeta e aguarde/exporte a requisição única **logo no início da execução** (em paralelo à etapa 3D local), minimizando o risco de o token expirar durante lotes longos de vídeo.
- Se um token expirar no meio da execução após o `submit` no Tripo3D, **nunca** reenvie a tarefa paga; salve `task_id` e `idempotency_key` para recuperação a custo 0 e informe imediatamente no retorno.

## 3. Isolamento Git e preparação

1. Sincronize com o remoto (`git fetch` / `git pull` preservando trabalho local) e isole as alterações em uma nova branch para a feature (ex.: `feat/<character_id>-animation-assets`).
2. **Copie os workflows originais para `<pasta_personagem>/workflows/originals/` antes de modificar qualquer campo.** Nunca altere os arquivos originais fora do projeto.
3. Crie a estrutura padronizada no repositório:
   `reference/`, `workflows/originals/`, `videos/`, `models/local_comfyui/textures/`, `models/meshy/animations/`, `models/tripo/`, `scripts/`, `logs/`.

## 4. Fluxo de geração (executado autonomamente após pré-voo aprovado)

Consulte [referência técnica e parâmetros validados](references/pipeline-reference.md) para detalhes de nós, gestão de VRAM, prevenção de artefatos e recuperação de falhas.

1. **Imagem de referência (A-pose simétrica, ComfyUI HTTP local):**
   - Gere 2–3 seeds (ex.: Krea 2 Turbo, 1:1, 1 MP, `Refine Prompt = false`, `LoRA = false`) usando a descrição do personagem.
   - Inspecione visualmente as candidatas e selecione uma **A-pose frontal simétrica de corpo inteiro** (cabeça aos pés com margem, braços e dedos separados do tronco, fundo neutro uniforme, iluminação neutra). Salve em `reference/<id>_reference.png`.
   - Chame `POST /free` no ComfyUI ao trocar de família de modelo.

2. **Catálogo de animações Triple-AAA:**
   - Assuma papel de Game Designer especialista em animação AAA para o arquétipo informado e liste todas as animações necessárias em 7 pilares: *Idle & Stance*, *Locomotion*, *Aerial & Traversal*, *Dodge & Mobility*, *Combat Offense (Combos & Skills)*, *Defense & Counter*, *Reactions, Death & Utility*.
   - Classifique prioridade (`core` vs `extended`) para garantir que o núcleo jogável rode primeiro em execuções com timeout.
   - Salve `animation_map.json` e `ANIMATION_MAP.md` com nome, categoria, loop/one-shot, uso em gameplay, prompt e caminho do vídeo/GLB.

3. **Modelo 3D local otimizado para games (ComfyUI HTTP local) + Tripo3D (em paralelo):**
   - Adapte cópia do workflow `3d_pixal3d_trellis2_web_optimized.json`: `target_face_count` entre 25.000–40.000 triângulos para personagem herói, texturas PBR em 2048 px (Base Color, Metallic, Roughness, Normal, Ambient Occlusion).
   - Gere o GLB a partir da imagem de referência, valide cabeçalho glTF 2.0, contagem de triângulos, UVs, normais e dimensões; salve `models/local_comfyui/metadata.json` com SHA-256 e chame `POST /free`.
   - **Tripo3D MCP (se aprovado no pré-voo, respeitando o teto máximo de créditos definido pelo usuário):**
     - Mantenha controle explícito dos créditos estimados acumulados antes de cada chamada paga (`tripo_image_to_model` ~35 cr ou `tripo_text_to_model` ~40 cr; `tripo_rig_model` ~20 cr; `tripo_retarget_model` ~10 cr/preset; `tripo_text_to_motion` ~20 cr; `tripo_export_model` 0 cr) e **nunca** exceda o teto máximo de créditos da sessão.
     - Para fidelidade máxima à imagem de referência aprovada, prefira `tripo_image_to_model` (upload via `tripo_create_image_upload_grant` + PUT + `quad: true`, `pbr: true`, `delight: true`, `texture_quality: "standard"`). Caso use `tripo_text_to_model`, mantenha `prompt_text` ≤ 2000 pontos de código Unicode com `idempotency_key` estável.
     - Se o orçamento permitir rig e animações, faça `tripo_rig_model` (`topology: "biped"`) e `tripo_retarget_model` com presets biped core dentro do teto de créditos.
     - Concluída a geração (e eventuais retargets), exporte os GLBs a custo 0 (`tripo_export_model` + `tripo_get_model_export`) logo no início da execução, antes de lotes longos de vídeo.

4. **Vídeos curtos consistentes de animação (≤ 5 s, ComfyUI HTTP local):**
   - Monte workflow de Reference-to-Video (ex.: MiniMax H3 Ref2V) ancorado na imagem `<Picture 1>`, 24 FPS, duração ≤ 5 s (ex.: `107` frames ≈ 4,46 s, `640×640`).
   - Trave consistência extrema em todos os prompts: câmera em tripé estática, corpo inteiro enquadrado da cabeça aos pés, fundo neutro uniforme, descrição fiel da armadura/roupa e compatibilidade com `MeshyVideoToMotionNode` (1 pessoa, corpo inteiro visível, 2–60 s, ≥ 300 px/lado).
   - **Benchmark obrigatório antes do lote:** gere 1 idle e 1 ação dinâmica e inspecione visualmente os frames. Se modo Turbo (4 steps) gerar ghosting da A-pose, mude para **20 steps sem LoRA Turbo** antes de rodar o lote completo.
   - Execute o lote em script Python **retomável** via HTTP local (pula MP4s já existentes, grava progresso por item, respeita o horário-limite com margem de segurança, roda 1 job por vez na GPU).

5. **Auto-Rig + Video-to-Motion + Retargeting 100% Locais (0 créditos — conforme escolha do usuário):**
   - **Se Opção A (Humanoides — licença comercial limpa):**
     - **Auto-Rig (1x):** execute `04a_optionA_autorig_mia_humanoid.api.json` (ou `scripts/run_local_mia_autorig.py`) gerando FBX/GLB rigado Mixamo em `models/local_rig_anim/`.
     - **Video-to-BVH (lote retomável):** execute `05a_optionA_video_to_motion_sam3d_body.api.json` (via `scripts/run_local_video_to_bvh.py`) para todos os vídeos em `videos/*.mp4` → `models/local_rig_anim/bvh/<anim_id>.bvh` e chame `POST /free`.
     - **Retargeting Blender Headless:** rode `blender --background --factory-startup --python scripts/retarget_bvh_to_glb_blender.py` gerando `models/local_rig_anim/animations/<anim_id>.glb` + o GLB unificado multi-clipe `models/local_rig_anim/<id>_local_animated_all.glb`.
   - **Se Opção B (Universal — Quadrúpedes / Monstros / Esqueletos Arbitrários):**
     - **Auto-Rig Universal (1x):** execute `04b_optionB_autorig_unirig_universal.api.json` (`skeleton_template: "articulationxl"` para monstros ou `"mixamo"` para humanoides) e revise pesos/articulações no Blender.
     - **Video-to-Motion Universal:** execute `05b_optionB_video_to_motion_mocapanything_v2.api.json` (`MCAPrepareRig` → conferir `front_view` → `MCAMocap` com `in_place: true`, `save_format: "GLB"` e `free_comfy_vram: true`). Registre no relatório o aviso de licença do dataset de treino (`phongdaot/MocapAnything#35`).
   - **Se Arquitetura Híbrida:** roteie automaticamente humanoides pela **Opção A**, monstros quadrúpedes/multi-pernas pela **Opção B** e criaturas amorfas/flutuantes por animação procedural em código.

## 5. Entrega, validação e notificação

- Atualize `ANIMATION_MAP.md`, `animation_map.json`, `README.md` e `PROGRESS.json` com caminhos relativos, hashes SHA-256, métricas de GLB, seeds, tempos e eventuais pendências/bloqueios reais.
- Execute verificações proporcionais do repositório (ex.: `npm run lint`, auditoria de assets, testes) garantindo que nada existente foi quebrado.
- Se o **MCP do Luno** foi validado no pré-voo, envie uma notificação simples confirmando o término (com resumo de vídeos/modelos produzidos e eventuais pendências).
- Use sub-agentes apenas para trabalho paralelo independente (como auditoria ou documentação), mantendo **execução estritamente serial na GPU local**.
