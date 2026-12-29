"""Testes locais dos relatórios de Game Dev. Sem dependências ou GPU."""
import json
from pathlib import Path
import runpy
import struct
import tempfile
import unittest


SCRIPTS = Path(__file__).resolve().parents[1] / "skills/game-dev/game-render-performance/scripts"
audit = runpy.run_path(str(SCRIPTS / "audit.py"))["audit"]
summarize = runpy.run_path(str(SCRIPTS / "frame_stats.py"))["summarize"]


class GameDevTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)

    def test_times(self):
        report = summarize([16, 8, 8, 8], 120)
        self.assertEqual(report["frames_per_second"], 100)
        self.assertEqual(report["p50_ms"], 8)
        self.assertEqual(report["p95_ms"], 16)
        self.assertEqual(report["over_budget_percent"], 25)
        self.assertTrue(report["short_sample_for_p99"])
        self.assertEqual(summarize(range(1, 101))["p99_ms"], 99)
        self.assertEqual(summarize([10], 100)["over_budget"], 0)

    def test_rejects_invalid_samples(self):
        for data in ([], [-1], [0], [float("inf")], [float("nan")]):
            with self.assertRaises(ValueError):
                summarize(data)
        with self.assertRaises(ValueError):
            summarize([1], 0)

    def test_source_hints_and_generated_files(self):
        for name, source in {
            "render.ts": "import {Scene} from 'three'",
            "Game.cs": "using UnityEngine;",
            "Actor.cpp": "TickComponent();",
            "logic.gd": "func _physics_process(delta):",
            "pbr.wgsl": "@fragment",
            "effects.rs": "use wgpu::Device;",
            "sound.js": "new AudioContext();",
        }.items():
            (self.root / name).write_text(source, encoding="utf-8")
        (self.root / "node_modules").mkdir()
        (self.root / "node_modules/vendor.js").write_text("new AudioContext();")
        hits = audit(self.root)["locations"]
        self.assertEqual(hits["audio"], ["sound.js:1"])
        for key in ("engine", "native_engine", "shaders", "simulation"):
            self.assertTrue(hits[key], key)

    def test_topologies_instances_and_bad_inputs(self):
        parts = [{"attributes": {"POSITION": 0}, "indices": 1}]
        parts += [{"attributes": {"POSITION": 0}, "mode": mode} for mode in (5, 6, 1)]
        doc = {
            "asset": {"version": "2.0"},
            "accessors": [{"count": 4}, {"count": 6}, {"count": 3}],
            "meshes": [{"primitives": parts}],
            "nodes": [{"mesh": 0}, {"mesh": 0, "extensions": {
                "EXT_mesh_gpu_instancing": {"attributes": {"TRANSLATION": 2}}
            }}],
            "materials": [{"doubleSided": True, "alphaMode": "BLEND"}],
        }
        payload = json.dumps(doc).encode()
        payload += b" " * (-len(payload) % 4)
        header = struct.pack("<4sIII4s", b"glTF", 2, 20 + len(payload), len(payload), b"JSON")
        (self.root / "scene.glb").write_bytes(header + payload)
        (self.root / "scene.gltf").write_bytes(payload)
        (self.root / "short.glb").write_bytes(b"glTF")
        parts[0]["indices"] = -1
        (self.root / "bad.gltf").write_text(json.dumps(doc))
        result = audit(self.root)
        self.assertEqual(len(result["errors"]), 2)
        self.assertEqual(len(result["assets"]), 2)
        for asset in result["assets"]:
            self.assertEqual(asset["triangles"], 6)
            self.assertEqual(asset["mesh_instances"], 4)
            self.assertEqual(asset["node_triangles"], 24)
            self.assertEqual(asset["primitive_vertices"], 16)
            self.assertEqual(asset["blended_materials"], 1)
