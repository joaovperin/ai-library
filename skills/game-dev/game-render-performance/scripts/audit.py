"""Inventário estático local. Não executa código do projeto nem altera arquivos."""
import argparse
import json
import os
import re
import struct
from pathlib import Path

SKIP = {".git", ".venv", "node_modules", "dist", "build", "coverage", "release",
        "Library", "Temp", "obj", "target", "Binaries", "Intermediate", "DerivedDataCache", "Saved", ".godot",
        ".next", ".cache", ".agents", ".codex", "__pycache__"}
PATTERNS = {
    "native_engine": r"UnityEngine|UnityEditor|UnrealEngine|UCLASS\(|CoreMinimal\.h|Godot|godot::|bevy::|wgpu::",
    "streaming": r"Addressables|LoadSceneAsync|StreamableManager|ResourceLoader|WorldPartition|load_threaded|AsyncOperation",
    "simulation": r"FixedUpdate|_physics_process|Physics\.Simulate|TickComponent|requestIdleCallback|fixedDeltaTime",
    "audio": r"AudioContext|AudioSource|AudioStreamPlayer|SoundCue|AudioMixer|AudioComponent|FMOD|Wwise",
    "shaders": r"ShaderGraph|ShaderMaterial|shader_type|@fragment|SV_Target|gl_FragColor|#pragma multi_compile",
    "engine": r"@babylonjs|babylonjs|from\s+['\"]three|@react-three|WebGPURenderer",
    "loop": r"requestAnimationFrame|runRenderLoop|setAnimationLoop|\.render\(|beginFrame|endFrame|maxFPS",
    "resolution": r"setPixelRatio|devicePixelRatio|setHardwareScalingLevel|setDrawingBufferSize",
    "passes": r"PostProcess|EffectComposer|RenderPipeline|RenderTarget|ShadowGenerator|shadowMap",
    "lighting": r"maxSimultaneousLights|PointLight|SpotLight|DirectionalLight",
    "geometry": r"InstancedMesh|thinInstance|addLODLevel|\.addLevel\(|mergeGeometries|MergeMeshes",
    "loading": r"GLTFLoader|AssetContainer|compileAsync|forceCompilation|whenReady|KTX2Loader",
    "lifetime": r"\.dispose\(|\.destroy\(|removeEventListener|stopRenderLoop",
}
RULES = {key: re.compile(pattern) for key, pattern in PATTERNS.items()}
MAX_HEADER = 16 * 1024 * 1024


def gltf_info(path):
    size = path.stat().st_size
    with path.open("rb") as stream:
        if path.suffix.lower() == ".glb":
            magic, version, total, count, kind = struct.unpack("<4sIII4s", stream.read(20))
            if (magic, version, total, kind) != (b"glTF", 2, size, b"JSON") or count > size - 20 or count % 4:
                raise ValueError("cabeçalho GLB inválido")
        else:
            count = size
        if count > MAX_HEADER:
            raise ValueError("JSON maior que 16 MiB")
        doc = json.loads(stream.read(count))
    accessors = doc.get("accessors", [])

    def checked(value):
        if type(value) is not int or not 0 <= value <= 0xFFFFFFFF:
            raise ValueError("índice ou contagem inválida")
        return value

    def accessor_count(index):
        value = checked(accessors[checked(index)]["count"])
        if value == 0:
            raise ValueError("accessor vazio")
        return value

    vertices = 0
    sums = []
    primitives = 0
    for mesh in doc.get("meshes", []):
        triangles = 0
        for part in mesh.get("primitives", []):
            primitives += 1
            mode = part.get("mode", 4)
            index = part["indices"] if "indices" in part else part["attributes"]["POSITION"]
            vertices += accessor_count(part["attributes"]["POSITION"])
            n = accessor_count(index)
            if type(mode) is not int or not 0 <= mode <= 6 or (mode == 4 and n % 3):
                raise ValueError("modo ou contagem incompatível")
            if mode == 4:
                triangles += n // 3
            elif mode in (5, 6):
                triangles += max(0, n - 2)
        sums.append(triangles)
    node_triangles = 0
    instances = 0
    for node in doc.get("nodes", []):
        if "mesh" not in node:
            continue
        attrs = node.get("extensions", {}).get("EXT_mesh_gpu_instancing", {}).get("attributes", {})
        totals = {accessor_count(index) for index in attrs.values()}
        if len(totals) > 1:
            raise ValueError("contagens de instâncias divergentes")
        copies = next(iter(totals), 1)
        instances += copies
        node_triangles += sums[checked(node["mesh"])] * copies
    images = doc.get("images", [])
    views = doc.get("bufferViews", [])
    return {
        "bytes": size, "triangles": sum(sums), "primitives": primitives,
        "node_triangles": node_triangles, "mesh_instances": instances,
        "primitive_vertices": vertices, "skins": len(doc.get("skins", [])),
        "animations": len(doc.get("animations", [])),
        "blended_materials": sum(m.get("alphaMode") == "BLEND" for m in doc.get("materials", [])),
        "materials": len(doc.get("materials", [])),
        "double_sided": sum(bool(m.get("doubleSided")) for m in doc.get("materials", [])),
        "images": len(images),
        "image_buffer_bytes": sum(checked(views[checked(i["bufferView"])]["byteLength"]) for i in images if "bufferView" in i),
        "extensions": [ext for ext in doc.get("extensionsUsed", []) if isinstance(ext, str)],
    }


def linked(path):
    # Também ignora junções do Windows nas versões sem Path.is_junction.
    try:
        return path.is_symlink() or bool(getattr(path.lstat(), "st_file_attributes", 0) & 0x400)
    except OSError:
        return True


def audit(root):
    assets, errors = [], []
    hits = {key: [] for key in RULES}
    for folder, dirs, files in os.walk(root, onerror=lambda e: errors.append(str(e))):
        base = Path(folder)
        dirs[:] = sorted(d for d in dirs if d not in SKIP and not linked(base / d))
        for name in sorted(files):
            path = base / name
            if linked(path) or not path.is_file():
                continue
            ext = path.suffix.lower()
            rel = path.relative_to(root).as_posix()
            try:
                if ext in {".glb", ".gltf"}:
                    assets.append({"path": rel, **gltf_info(path)})
                elif ext in {".ts", ".tsx", ".js", ".jsx", ".mjs", ".vue", ".svelte", ".html", ".cjs",
                             ".cs", ".cpp", ".h", ".rs", ".gd", ".gdshader", ".shader", ".hlsl", ".glsl", ".wgsl"}:
                    if name.endswith((".min.js", ".d.ts")) or path.stat().st_size > 2_000_000:
                        continue
                    with path.open(encoding="utf-8", errors="replace") as src:
                        for line, text in enumerate(src, 1):
                            for key, regex in RULES.items():
                                if len(hits[key]) < 30 and regex.search(text):
                                    hits[key].append(f"{rel}:{line}")
            except (OSError, ValueError, struct.error, IndexError, TypeError, KeyError, AttributeError, RecursionError) as exc:
                errors.append(f"{rel} ({type(exc).__name__})")
    return {"assets": sorted(assets, key=lambda a: -a["triangles"]), "locations": hits, "errors": errors}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    args = parser.parse_args()
    if not args.project.is_dir():
        parser.error("Informe a raiz do projeto.")
    print(json.dumps(audit(args.project.resolve()), indent=2, ensure_ascii=False))
