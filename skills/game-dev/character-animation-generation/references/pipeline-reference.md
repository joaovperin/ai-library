# Referência Técnica do Pipeline (ComfyUI HTTP Local + Meshy + Tripo3D)

## Comunicação 100% Local com ComfyUI via HTTP (sem MCP)

- Toda comunicação com o ComfyUI é feita por scripts Python usando apenas biblioteca padrão (`urllib.request`, `json`, `pathlib`, `hashlib`), apontando para o servidor local (padrão `http://127.0.0.1:8188`):
  - `GET /system_stats` — checagem de saúde, GPU/VRAM e pastas de entrada/saída.
  - `GET /queue` e `GET /object_info/<NodeClass>` — fila e validação de nós disponíveis.
  - `POST /upload/image` — envio da imagem de referência (ou cópia para a pasta `input` reportada pelo `/system_stats`).
  - `POST /prompt` — enfileiramento de workflow em formato API (`{"prompt": <grafo>, "client_id": ...}`, com `extra_data: {"api_key_comfy_org": ...}` somente em memória via variável de ambiente `COMFY_API_KEY` quando usar nós Partner API).
  - `GET /history/<prompt_id>` — acompanhamento até estado terminal (`success` ou `error`).
  - `GET /view?filename=...&subfolder=...&type=output` — download do arquivo gerado (ou cópia direta da pasta `output` local).
  - `POST /free` com `{"unload_models": true, "free_memory": true}` — liberação explícita de VRAM entre etapas diferentes.
- **Nunca** presuma nem exija servidor MCP do ComfyUI.

## Gestão de VRAM e Estabilidade

- Execute **1 tarefa de GPU por vez** (nunca enfileire imagem, 3D e vídeo em paralelo na mesma GPU).
- Sempre chame `POST /free` ao trocar de família de modelo (ex.: Krea 2 → Pixal3D/Trellis 2 → MiniMax H3).
- Em caso de OOM, chame `/free`, aguarde 15–20 s, reduza resolução/duração ou habilite `MiniMaxH3ContextWindows` e tente no máximo 2 vezes.
- Nunca reinicie um servidor ComfyUI ocupado; se deixar de responder, salve `PROGRESS.json` e encerre com relatório limpo.

## Regras de Consistência para Vídeos de Animação

- **Âncora visual única:** use sempre o mesmo arquivo `reference/<id>_reference.png` conectado a `MiniMaxH3ReferenceToVideo` (`<Picture 1>`).
- **Qualidade vs. Turbo:** valide 1–2 vídeos antes do lote. Em MiniMax H3 Ref2V, o LoRA Turbo de 4 steps pode gerar artefatos laterais ("ghosting" dos braços da A-pose). A geração completa em **20 steps sem LoRA Turbo** elimina o ghosting e melhora física de capas/tecidos e leitura de golpes.
- **Formato compatível com Meshy Video-to-Motion:**
  - 1 único personagem humanoide, corpo inteiro da cabeça aos pés dentro do quadro durante todo o clipe.
  - Câmera fixa em tripé (zero zoom/pan/cortes), fundo neutro uniforme.
  - Duração de 2 a 60 s (ideal: `107` frames a 24 FPS ≈ 4,46 s, respeitando o teto ≤ 5 s e a grade `17k + 5` do MiniMax H3).
  - Resolução mínima de 300 px por lado (ideal: `640×640`, múltiplo de 32).

## Gotchas Validados de Nós, Tokens e APIs

- **Duração de tokens OAuth (Tripo3D e Luno):** antes de iniciar execuções longas ou overnight, verifique se a sessão MCP foi renovada recentemente. Execute e exporte a chamada única do Tripo3D **no início da rodada** (antes do lote de vídeos), evitando expiração do token no meio da madrugada.
- **Proibição de nós cloud no ComfyUI (`api_node: true`):** todos os workflows do ComfyUI devem ser **100% locais e gratuitos (0 créditos)**. Nunca substitua por nós `Meshy*Node` / Partner API. Use **`ComfyUI-UniRig` (`MIAAutoRig` / `UniRigAutoRig`)** para auto-rig local, **`SAM 3D Body` nativo (`SAM3DBody_Loader` → `SAM3DBody_Predict` → `SAM3DBody_Smooth` → `BuildPoseFile(format="bvh")`)** para extração de movimento 3D local a partir de vídeo (checkpoint `Comfy-Org/sam-3d-body` em `models/detection/sam_3d_body_dinov3_bf16.safetensors`), e **Blender headless (`--background --factory-startup`)** para retargeting `.bvh` → `.glb` animado.
- **Tripo3D MCP (controle de orçamento em créditos):**
  - Verifique se há ferramenta de saldo de créditos no MCP conectado; se não houver (caso atual do Tripo Studio MCP pessoal), informe isso explicitamente, liste os custos base de referência (`image_to_model` HD v3.1 + 2K/PBR/quad ≈ 35 cr; `text_to_model` ≈ 40 cr; `rig_model` ≈ 20 cr; `retarget_model` ≈ 10 cr/clipe; `text_to_motion` ≈ 20 cr; `export_model` = 0 cr) e **pergunte o teto máximo de créditos da sessão** antes de submeter qualquer tarefa paga.
  - `prompt_text` (em `tripo_text_to_model`) tem limite rígido de **2000 pontos de código Unicode**.
  - Sempre salve `task_id` e `idempotency_key` imediatamente após o `submit` para recuperação sem custo extra caso o OAuth expire.

## Checklist de Validação Antes de Encerrar

- [ ] Pré-voo executado antes de gerar (ComfyUI HTTP local, Meshy auth, Tripo3D MCP + validade de token, Luno MCP).
- [ ] Branch isolada criada a partir do estado atualizado do remoto.
- [ ] Workflows originais preservados sem alteração em `workflows/originals/`.
- [ ] Imagem de referência validada visualmente (A-pose simétrica, corpo inteiro, fundo neutro).
- [ ] `ANIMATION_MAP.md` e `animation_map.json` sincronizados com todos os MP4s reais e seus hashes.
- [ ] GLB local validado (glTF 2.0, triângulos dentro do orçamento, UVs, normais, PBR).
- [ ] Status transparente de Meshy e Tripo3D (arquivos entregues ou instruções de recuperação sem retrabalho).
- [ ] Verificação de horário-limite respeitada (parada limpa antes do deadline).
- [ ] Notificação Luno enviada (quando validada no pré-voo) ou pendência registrada no relatório.
