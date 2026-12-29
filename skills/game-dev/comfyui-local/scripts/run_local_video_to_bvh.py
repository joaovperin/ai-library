"""100% Local Video-to-BVH motion extraction via native ComfyUI SAM 3D Body nodes (0 credits)."""

from __future__ import annotations

import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import comfy_client as cc  # noqa: E402

MODEL_FILE = "sam_3d_body_dinov3_bf16.safetensors"


def log(msg: str) -> None:
    line = f"[{cc.now_iso()}] {msg}"
    print(line, flush=True)
    log_file = ROOT / "logs/local_sam3d_bvh.log"
    log_file.parent.mkdir(parents=True, exist_ok=True)
    with log_file.open("a", encoding="utf-8") as f:
        f.write(line + "\n")


def main() -> int:
    catalog_path = ROOT / "animation_map.json"
    catalog = json.loads(catalog_path.read_text(encoding="utf-8"))

    bvh_dir = ROOT / "models/local_rig_anim/bvh"
    bvh_dir.mkdir(parents=True, exist_ok=True)
    meta_path = ROOT / "models/local_rig_anim/bvh_metadata.json"
    meta = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.exists() else {
        "provider": "ComfyUI Local Native SAM 3D Body (0 credits, 100% offline)",
        "model_file": MODEL_FILE,
        "clips": {},
    }

    total = len(catalog["animations"])
    done = 0
    for idx, anim in enumerate(catalog["animations"], 1):
        aid = anim["id"]
        vid_path = ROOT / anim["video_file"]
        if not vid_path.exists():
            log(f"[{idx}/{total}] SKIP missing video: {vid_path}")
            continue

        dest_bvh = bvh_dir / f"{aid}.bvh"
        if dest_bvh.exists() and dest_bvh.stat().st_size > 10_000:
            done += 1
            if aid not in meta["clips"]:
                meta["clips"][aid] = {
                    "bvh": str(dest_bvh.relative_to(ROOT)).replace("\\", "/"),
                    "bytes": dest_bvh.stat().st_size,
                    "sha256": cc.sha256_file(dest_bvh),
                }
            continue

        staged_vid = cc.stage_input_file(vid_path, f"knight_{aid}.mp4")
        wf = {
            "1": {"class_type": "LoadVideo", "inputs": {"file": staged_vid}},
            "2": {"class_type": "GetVideoComponents", "inputs": {"video": ["1", 0]}},
            "3": {"class_type": "SAM3DBody_Loader", "inputs": {"model_file": MODEL_FILE}},
            "4": {
                "class_type": "SAM3DBody_Predict",
                "inputs": {
                    "sam3d_body_model": ["3", 0],
                    "image": ["2", 0],
                    "run_hand_refinement": True,
                    "fov": 0.0,
                    "batch_size": 32,
                },
            },
            "5": {
                "class_type": "SAM3DBody_Smooth",
                "inputs": {
                    "mhr_pose_data": ["4", 0],
                    "strength": 0.85,
                    "method": "savgol",
                    "window": 7,
                    "rotation_threshold_degrees": 30.0,
                },
            },
            "6": {
                "class_type": "BuildPoseFile",
                "inputs": {
                    "pose_data": ["5", 0],
                    "format": "bvh",
                    "format.units": "cm",
                    "fps": 24.0,
                    "camera_translation": "off",
                    "track_index": 0,
                    "sam3d_body_model": ["3", 0],
                },
            },
            "7": {
                "class_type": "SaveGLB",
                "inputs": {
                    "mesh": ["6", 0],
                    "filename_prefix": f"3d/sam3d_knight_{aid}",
                },
            },
        }
        t0 = time.time()
        log(f"[{idx}/{total}] Extracting local SAM3DBody BVH for {aid}...")
        pid = cc.queue_prompt(wf)
        hist = cc.wait_for_prompt(pid, timeout_seconds=300, poll_interval=2.0, log_fn=log)
        bvhs = cc.find_outputs_by_ext(hist, (".bvh",))
        if not bvhs:
            raise RuntimeError(f"No BVH output for {aid}: {hist.get('outputs')}")
        cc.download_output_item(bvhs[0][1], dest_bvh)
        elapsed = round(time.time() - t0, 2)
        meta["clips"][aid] = {
            "prompt_id": pid,
            "bvh": str(dest_bvh.relative_to(ROOT)).replace("\\", "/"),
            "bytes": dest_bvh.stat().st_size,
            "sha256": cc.sha256_file(dest_bvh),
            "elapsed_s": elapsed,
        }
        meta["updated_at"] = cc.now_iso()
        meta_path.write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
        done += 1
        log(f"[{idx}/{total}] DONE {aid} -> {dest_bvh.name} ({dest_bvh.stat().st_size} bytes in {elapsed}s)")

    cc.free_memory()
    log(f"ALL DONE: {done}/{total} local BVH clips extracted.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
