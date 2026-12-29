# Catálogo de Workflows Prontos (100% Locais · 0 Créditos)

Todos os arquivos abaixo ficam em `workflows/` desta skill. **Copie o JSON desejado para o projeto antes de editar** e envie ao servidor ComfyUI local via `POST http://127.0.0.1:8188/prompt` (`.api.json`) ou abra no ComfyUI Desktop (`.ui.json`). **Nenhum workflow desta skill usa nós Partner API pagos (`api_node: true`).**

| Arquivo | Opção / Tipo | Capacidade principal | Modelos / Extensões exigidos | Licença comercial |
| --- | --- | --- | --- | --- |
| `workflows/01_reference_image_krea2.api.json` | Base · Imagem 2D | Gera referência 1:1 (1 MP) limpa em A-pose/neutro com prompt verbatim. | `krea2_turbo_fp8_scaled.safetensors`, `qwen3vl_4b_fp8_scaled.safetensors`, `qwen_image_vae.safetensors` | Verificar termos da imagem gerada / uso comercial |
| `workflows/02_animation_video_minimax_h3_r2v.api.json` / `.ui.json` | Base · Vídeo Ref2V | Clipes curtos consistentes (107 frames ≈ 4,46 s @ 24 FPS, `640×640`, 20 steps) ancorados em `<Picture 1>` com câmera fixa. | `minimax_h3_ref2va_pruned_int8_convrot.safetensors`, `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors`, `minimax_h3_video_vae_int8_convrot.safetensors` | Uso como vídeo de referência intermediário para mocap local |
| `workflows/03_3d_model_pixal3d_trellis2_game_ready.api.json` | Base · 3D Single-View | Imagem única → GLB game-ready glTF 2.0 com remesh, decimação configurável, UV unwrap e bake PBR 2K (Base Color, Metallic, Roughness, Normal, AO). | `pixal3d_int8_convrot.safetensors` ou `trellis_2_int8_convrot.safetensors`, `trellis_2_{shape,texture}_vae_bf16.safetensors`, `dino_v3_L_naf_fp32.safetensors`, `moge_2_vitl_normal_fp16.safetensors`, `birefnet.safetensors` | **MIT** (seguro para venda global) |
| `workflows/03b_3d_model_pixal3d_multiview_game_ready.api.json` | Base · 3D Multiview | 4 vistas (Frente/Esquerda/Costas/Direita) → GLB game-ready PBR 2K com fidelidade traseira/assimétrica para protagonistas e chefes. | `pixal3d_multiview_int8_convrot.safetensors` + mesmos VAEs/DINOv3/BiRefNet acima | **MIT** (seguro para venda global) |
| `workflows/04a_optionA_autorig_mia_humanoid.api.json` | **Opção A** · Auto-Rig Humanoide | Auto-rig rápido (`Make-It-Animatable`) gerando esqueleto compatível com Mixamo (`reset_to_rest: true`) e skinning em FBX/GLB. | `PozzettiAndrea/ComfyUI-UniRig` + `models/mia/{bw,bw_normal,joints,joints_coarse,pose}.pth` | **MIT** (seguro para venda global) |
| `workflows/05a_optionA_video_to_motion_sam3d_body.api.json` | **Opção A** · Video-to-BVH Humanoide | Extrai movimento 3D humanoide (corpo + mãos, ~14s/clipe) com suavização Savitzky-Golay e exporta `.bvh` in-place para retarget headless via `scripts/retarget_bvh_to_glb_blender.py`. | Nós nativos `SAM3DBody_*` + `BuildPoseFile` + `models/detection/sam_3d_body_dinov3_bf16.safetensors` + Blender 4.2+/5.x | **Meta SAM License** (sem SMPL; seguro para venda global) |
| `workflows/04b_optionB_autorig_unirig_universal.api.json` | **Opção B** · Auto-Rig Universal | Auto-rig universal (`UniRig` SIGGRAPH 2025) para **quadrúpedes, insetoides, dragões, demônios e humanoides**. | `PozzettiAndrea/ComfyUI-UniRig` + `models/unirig/{skeleton,skin}.safetensors` | **MIT** (seguro para venda global) |
| `workflows/05b_optionB_video_to_motion_mocapanything_v2.api.json` | **Opção B** · Video-to-Motion Universal | Extrai movimento de vídeo diretamente para **qualquer esqueleto alvo** (quadrúpede/monstro/humanoide) com `in_place`, `foot_lock` e `stabilize`, exportando GLB/FBX/BVH. | `Linchwe/ComfyUI-MoCapAnything-V2` + `models/mocapanything/` (~4 GB: `MoCapAnythingV2`, `DINOv2`, `BiRefNet`, `SAM2`, `T5`) + Blender 4.2+/5.x | **MIT / Apache-2.0 — COM AVISO:** pesos V2 treinados com *Truebones Zoo*; acompanhe `phongdaot/MocapAnything#35` antes de lançar jogo comercial |

## Scripts reutilizáveis em `scripts/` desta skill

- `scripts/run_local_mia_autorig.py` — Executa o MIA Auto-Rig via ambiente `pixi` isolado do `ComfyUI-UniRig` (sem precisar reiniciar o ComfyUI Desktop).
- `scripts/run_local_video_to_bvh.py` — Lote retomável de extração de `.bvh` via `SAM 3D Body` nativo (Opção A).
- `scripts/retarget_bvh_to_glb_blender.py` — Retargeting headless no Blender 4.x/5.x (`.bvh` do SAM 3D Body → GLBs individuais + 1 GLB multi-clipe WebP com `animationGroups` nomeados).

## Campos mais editados por workflow

- **`01_reference_image_krea2.api.json`:** nó `30:19` (`value` = prompt), nó `30:3` (`seed`), nó `49` (`aspect_ratio`, `megapixels`), nó `29` (`filename_prefix`).
- **`02_animation_video_minimax_h3_r2v.api.json`:** nó `14` (`image`), nó `15` (`prompt` com `<Picture 1>`, `width`, `height`, `length` na grade `17k+5`), nó `19` (`noise_seed`), nó `23` (`filename_prefix`).
- **`03_3d_model_pixal3d_trellis2_game_ready.api.json`:** nó `122` (`image`), nó `186` (`target_face_count`: `<= 30000` herói, `<= 15000` monstro comum), nó `288` (`value` = resolução das texturas, `<= 2048`), nó `316` (`false` = Pixal3D, `true` = TRELLIS.2), nó `322` (`filename_prefix`).
- **`03b_3d_model_pixal3d_multiview_game_ready.api.json`:** nós `401` (`front`), `402` (`left`), `403` (`back`), `404` (`right`), nó `186` (`target_face_count`), nó `322` (`filename_prefix`).
- **`04a_optionA_autorig_mia_humanoid.api.json` / `04b_optionB_autorig_unirig_universal.api.json`:** nó `1` (`file_path`), nó `3` (`fbx_name`, `skeleton_template` = `articulationxl` para criaturas ou `mixamo` para humanoides).
- **`05a_optionA_video_to_motion_sam3d_body.api.json`:** nó `1` (`file` = vídeo MP4), nó `3` (`model_file`), nó `5` (`strength`, `method`, `window`), nó `6` (`format: "bvh"`, `fps`), nó `7` (`filename_prefix`).
- **`05b_optionB_video_to_motion_mocapanything_v2.api.json`:** nó `1` (`file` = vídeo MP4), nó `2` (`fbx_file`, `name`, `front` = `+z`/`-z`/`+x`/`-x`, `blender_path`), nó `3` (`filename_prefix`, `save_format` = `GLB`/`FBX`/`BVH`, `in_place`, `foot_lock`, `stabilize`).
