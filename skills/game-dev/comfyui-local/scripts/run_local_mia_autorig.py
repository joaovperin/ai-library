"""Run local Make-It-Animatable (MIA) Auto-Rig on a GLB mesh using ComfyUI-UniRig's isolated env (0 credits).

Works either via ComfyUI HTTP (`workflows/04_local_autorig_mia_humanoid.api.json`) when ComfyUI has loaded
ComfyUI-UniRig, or directly via ComfyUI-UniRig's isolated pixi Python environment without restarting ComfyUI.
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

DESKTOP = Path(os.environ.get("LOCALAPPDATA", Path.home())) / "Comfy-Desktop"
COMFY_ROOT = Path(os.environ.get("COMFY_ROOT", DESKTOP / "ComfyUI-Installs/ComfyUI/ComfyUI"))
UNIRIG_ROOT = COMFY_ROOT / "custom_nodes" / "ComfyUI-UniRig"
MIA_MODELS_DIR = Path(os.environ.get("MIA_MODELS_PATH", DESKTOP / "ComfyUI-Shared/models/mia"))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input-glb", required=True)
    parser.add_argument("--output-fbx", required=True)
    parser.add_argument("--no-fingers", action="store_true")
    parser.add_argument("--use-normal", action="store_true", default=True)
    parser.add_argument("--no-reset-to-rest", action="store_true")
    args = parser.parse_args()
    # Prevent ComfyUI's internal cli_args parser from rejecting our CLI flags
    sys.argv = [sys.argv[0]]

    os.environ["MIA_MODELS_PATH"] = str(MIA_MODELS_DIR)

    # Put ComfyUI and ComfyUI-UniRig on sys.path so mia_inference imports cleanly
    os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"
    sys.path.insert(0, str(COMFY_ROOT))
    sys.path.insert(0, str(UNIRIG_ROOT))

    # Load trimesh mesh FIRST (before bpy/torch OpenMP DLLs collide during numpy SVD!)
    import trimesh

    mesh_path = Path(args.input_glb)
    out_path = Path(args.output_fbx)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    print(f"[mia-local] Loading mesh: {mesh_path}", flush=True)
    loaded = trimesh.load(str(mesh_path), process=False, maintain_order=True)
    if isinstance(loaded, trimesh.Scene):
        if len(loaded.geometry) == 1:
            loaded = next(iter(loaded.geometry.values()))
        else:
            loaded = trimesh.util.concatenate(list(loaded.geometry.values()))
    print(f"[mia-local] Mesh loaded: {len(loaded.vertices)} verts, {len(loaded.faces)} faces", flush=True)

    # Load torch + MIA models AFTER trimesh dump, BEFORE bpy
    import torch  # noqa: F401
    import importlib.util

    # Import mia_inference directly without triggering nodes/__init__.py -> mesh_io -> bpy!
    import types
    nodes_pkg = types.ModuleType("nodes")
    nodes_pkg.__path__ = [str(UNIRIG_ROOT / "nodes")]
    sys.modules["nodes"] = nodes_pkg
    from nodes.mia_inference import load_mia_models, get_cached_models, run_mia_inference

    print("[mia-local] Loading Make-It-Animatable models...", flush=True)
    cache_key = load_mia_models(dtype="fp32")
    models = get_cached_models(cache_key)

    print(f"[mia-local] Running MIA auto-rig -> {out_path}", flush=True)
    res = run_mia_inference(
        mesh=loaded,
        models=models,
        output_path=str(out_path),
        no_fingers=args.no_fingers,
        use_normal=args.use_normal,
        reset_to_rest=not args.no_reset_to_rest,
    )
    print(f"[mia-local] DONE: {res} ({Path(res).stat().st_size} bytes)", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
