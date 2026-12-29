"""Headless Blender 4.x/5.x retargeting: SAM 3D Body MHR BVH -> Rigged Mixamo/UniRig FBX/GLB -> Animated GLB.

100% local, zero cloud, zero external addons required.

Usage (single clip):
    blender --background --factory-startup --python retarget_bvh_to_glb_blender.py -- \
        --rig knight_local_mixamo.fbx \
        --bvh models/local_rig_anim/bvh/01_idle_relaxed.bvh \
        --out models/local_rig_anim/animations/01_idle_relaxed.glb \
        --clip-name 01_idle_relaxed

Usage (batch directory -> individual GLBs + combined multi-clip GLB):
    blender --background --factory-startup --python retarget_bvh_to_glb_blender.py -- \
        --rig knight_local_mixamo.fbx \
        --bvh-dir models/local_rig_anim/bvh \
        --out-dir models/local_rig_anim/animations \
        --combined-out models/local_rig_anim/knight_animated_all.glb
"""

from __future__ import annotations

import argparse
import math
import sys
from pathlib import Path

import bpy
from mathutils import Matrix, Quaternion, Vector

# Verified SAM 3D Body (MHR 127-joint) BVH joint indices
# Confirmed via Blender rest/frame-1 inspection (character faces -Y, +X is character's left):
#   Hips: Hips
#   Left Leg (+X):  joint_002 (UpLeg) -> joint_003 (Leg) -> joint_004 (Foot) -> joint_006/008 (Toe)
#   Right Leg (-X): joint_018 (UpLeg) -> joint_019 (Leg) -> joint_020 (Foot) -> joint_022/024 (Toe)
#   Spine/Head:     joint_034 -> joint_035 -> joint_036 -> joint_037 -> joint_110 (Neck) -> joint_113 (Head) -> joint_126 (HeadTop)
#   Left Arm (+X):  joint_074 (Shoulder) -> joint_075 (Arm) -> joint_076 (ForeArm) -> joint_077 (Hand)
#   Right Arm (-X): joint_038 (Shoulder) -> joint_039 (Arm) -> joint_040 (ForeArm) -> joint_041 (Hand)
MHR_SEGMENTS = {
    "Hips": ("Hips", "joint_034"),
    "Spine": ("joint_034", "joint_035"),
    "Spine1": ("joint_035", "joint_036"),
    "Spine2": ("joint_036", "joint_037"),
    "Neck": ("joint_110", "joint_113"),
    "Head": ("joint_113", "joint_126"),
    "LeftShoulder": ("joint_074", "joint_075"),
    "LeftArm": ("joint_075", "joint_076"),
    "LeftForeArm": ("joint_076", "joint_077"),
    "RightShoulder": ("joint_038", "joint_039"),
    "RightArm": ("joint_039", "joint_040"),
    "RightForeArm": ("joint_040", "joint_041"),
    "LeftUpLeg": ("joint_002", "joint_003"),
    "LeftLeg": ("joint_003", "joint_004"),
    "LeftFoot": ("joint_004", "joint_008"),
    "RightUpLeg": ("joint_018", "joint_019"),
    "RightLeg": ("joint_019", "joint_020"),
    "RightFoot": ("joint_020", "joint_024"),
}

# Candidate bone name aliases on target rig (Mixamo / MIA / UniRig / Tripo)
TARGET_ALIASES = {
    "Hips": ["mixamorig:Hips", "Hips", "pelvis", "Pelvis"],
    "Spine": ["mixamorig:Spine", "Spine", "spine_01"],
    "Spine1": ["mixamorig:Spine1", "Spine1", "spine_02"],
    "Spine2": ["mixamorig:Spine2", "Spine2", "spine_03", "Chest"],
    "Neck": ["mixamorig:Neck", "Neck", "neck_01"],
    "Head": ["mixamorig:Head", "Head", "head"],
    "LeftShoulder": ["mixamorig:LeftShoulder", "LeftShoulder", "clavicle_l"],
    "LeftArm": ["mixamorig:LeftArm", "LeftArm", "upperarm_l"],
    "LeftForeArm": ["mixamorig:LeftForeArm", "LeftForeArm", "lowerarm_l"],
    "RightShoulder": ["mixamorig:RightShoulder", "RightShoulder", "clavicle_r"],
    "RightArm": ["mixamorig:RightArm", "RightArm", "upperarm_r"],
    "RightForeArm": ["mixamorig:RightForeArm", "RightForeArm", "lowerarm_r"],
    "LeftUpLeg": ["mixamorig:LeftUpLeg", "LeftUpLeg", "thigh_l"],
    "LeftLeg": ["mixamorig:LeftLeg", "LeftLeg", "calf_l"],
    "LeftFoot": ["mixamorig:LeftFoot", "LeftFoot", "foot_l"],
    "RightUpLeg": ["mixamorig:RightUpLeg", "RightUpLeg", "thigh_r"],
    "RightLeg": ["mixamorig:RightLeg", "RightLeg", "calf_r"],
    "RightFoot": ["mixamorig:RightFoot", "RightFoot", "foot_r"],
}

ORDERED_ROLES = [
    "Hips",
    "Spine",
    "Spine1",
    "Spine2",
    "Neck",
    "Head",
    "LeftShoulder",
    "LeftArm",
    "LeftForeArm",
    "RightShoulder",
    "RightArm",
    "RightForeArm",
    "LeftUpLeg",
    "LeftLeg",
    "LeftFoot",
    "RightUpLeg",
    "RightLeg",
    "RightFoot",
]


def _clean_scene() -> None:
    bpy.ops.wm.read_factory_settings(use_empty=True)


def _import_rig(rig_path: Path):
    ext = rig_path.suffix.lower()
    if ext == ".fbx":
        bpy.ops.import_scene.fbx(filepath=str(rig_path), automatic_bone_orientation=False)
    elif ext in (".glb", ".gltf"):
        bpy.ops.import_scene.gltf(filepath=str(rig_path))
    else:
        raise ValueError(f"Unsupported rig format: {rig_path}")

    armatures = [o for o in bpy.data.objects if o.type == "ARMATURE"]
    meshes = [o for o in bpy.data.objects if o.type == "MESH"]
    if not armatures:
        raise RuntimeError(f"No armature found in {rig_path}")
    return armatures[0], meshes


def _resolve_target_bones(arm_obj) -> dict[str, str]:
    existing = {b.name for b in arm_obj.data.bones}
    lower_map = {b.name.lower(): b.name for b in arm_obj.data.bones}
    resolved: dict[str, str] = {}
    for role, aliases in TARGET_ALIASES.items():
        for a in aliases:
            if a in existing:
                resolved[role] = a
                break
            if a.lower() in lower_map:
                resolved[role] = lower_map[a.lower()]
                break
    return resolved


def _orthonormal_basis(y_dir: Vector, side_hint: Vector) -> Matrix:
    """Build a right-handed 3x3 rotation matrix with column Y = y_dir, X aligned to side_hint."""
    y = y_dir.normalized()
    if y.length < 1e-6:
        return Matrix.Identity(3)
    x = side_hint - y * side_hint.dot(y)
    if x.length < 1e-4:
        fallback = Vector((1.0, 0.0, 0.0)) if abs(y.x) < 0.9 else Vector((0.0, 0.0, 1.0))
        x = fallback - y * fallback.dot(y)
    x.normalize()
    z = x.cross(y).normalized()
    x = y.cross(z).normalized()
    # Columns are X, Y, Z
    m = Matrix((x, y, z)).transposed()
    return m


def _compute_role_frames_from_positions(pts: dict[str, Vector]) -> dict[str, Matrix]:
    """Build consistent anatomical 3x3 frames for each role from 3D joint positions."""
    frames: dict[str, Matrix] = {}

    hip_left = (pts["LeftUpLeg"] - pts["RightUpLeg"]).normalized()
    sh_left = (pts["LeftArm"] - pts["RightArm"]).normalized()
    torso_up = (pts["Spine2"] - pts["Hips"]).normalized()
    torso_fwd = hip_left.cross(torso_up).normalized()
    chest_fwd = sh_left.cross(torso_up).normalized()

    def seg(a: str, b: str) -> Vector:
        v = pts[b] - pts[a]
        return v.normalized() if v.length > 1e-5 else Vector((0.0, 0.0, 1.0))

    # Torso & head
    frames["Hips"] = _orthonormal_basis(seg("Hips", "Spine"), hip_left)
    frames["Spine"] = _orthonormal_basis(seg("Spine", "Spine1"), hip_left.lerp(sh_left, 0.35))
    frames["Spine1"] = _orthonormal_basis(seg("Spine1", "Spine2"), hip_left.lerp(sh_left, 0.7))
    frames["Spine2"] = _orthonormal_basis(seg("Spine2", "Neck"), sh_left)
    frames["Neck"] = _orthonormal_basis(seg("Neck", "Head"), sh_left)
    head_left = sh_left
    if "LeftEye" in pts and "RightEye" in pts and (pts["LeftEye"] - pts["RightEye"]).length > 1e-3:
        head_left = (pts["LeftEye"] - pts["RightEye"]).normalized()
    frames["Head"] = _orthonormal_basis(seg("Head", "HeadTop"), head_left)

    # Shoulders & Arms
    for side, sign in (("Left", 1.0), ("Right", -1.0)):
        u_vec = seg(f"{side}Arm", f"{side}ForeArm")
        f_vec = seg(f"{side}ForeArm", f"{side}Hand")
        s_vec = seg(f"{side}Shoulder", f"{side}Arm")
        frames[f"{side}Shoulder"] = _orthonormal_basis(s_vec, chest_fwd)
        # Elbow hinge hint: cross(upper, fore) stabilizes twist when elbow bends
        bend = u_vec.cross(f_vec)
        arm_hint = chest_fwd
        if bend.length > 0.12:
            # Make sure hint stays roughly aligned with anatomical side
            cand = bend.normalized()
            if cand.dot(torso_up * sign) < 0:
                cand = -cand
            arm_hint = chest_fwd.lerp(cand, min(1.0, bend.length)).normalized()
        frames[f"{side}Arm"] = _orthonormal_basis(u_vec, arm_hint)
        frames[f"{side}ForeArm"] = _orthonormal_basis(f_vec, arm_hint)

    # Legs & Feet
    for side in ("Left", "Right"):
        t_vec = seg(f"{side}UpLeg", f"{side}Leg")
        s_vec = seg(f"{side}Leg", f"{side}Foot")
        f_vec = seg(f"{side}Foot", f"{side}Toe")
        # Knee bends backward: hip_left is stable anatomical X for thighs/shins
        frames[f"{side}UpLeg"] = _orthonormal_basis(t_vec, hip_left)
        frames[f"{side}Leg"] = _orthonormal_basis(s_vec, hip_left)
        frames[f"{side}Foot"] = _orthonormal_basis(f_vec, hip_left)

    return frames


def _extract_target_rest_points(arm_obj, role_to_bone: dict[str, str]) -> dict[str, Vector]:
    mw = arm_obj.matrix_world
    pts: dict[str, Vector] = {}
    for role, bname in role_to_bone.items():
        b = arm_obj.data.bones[bname]
        pts[role] = mw @ b.head_local
    # Derive tip endpoints from bone tails
    for tip_role, src_role in (
        ("HeadTop", "Head"),
        ("LeftHand", "LeftForeArm"),
        ("RightHand", "RightForeArm"),
        ("LeftToe", "LeftFoot"),
        ("RightToe", "RightFoot"),
    ):
        if src_role in role_to_bone:
            b = arm_obj.data.bones[role_to_bone[src_role]]
            pts[tip_role] = mw @ b.tail_local
    return pts


def _extract_bvh_frame_points(bvh_arm) -> dict[str, Vector]:
    mw = bvh_arm.matrix_world

    def jpos(jname: str) -> Vector:
        pb = bvh_arm.pose.bones[jname]
        return mw @ pb.head

    return {
        "Hips": jpos("Hips"),
        "Spine": jpos("joint_034"),
        "Spine1": jpos("joint_035"),
        "Spine2": jpos("joint_036"),
        "Neck": jpos("joint_110"),
        "Head": jpos("joint_113"),
        "HeadTop": jpos("joint_126"),
        "LeftEye": jpos("joint_124"),
        "RightEye": jpos("joint_122"),
        "LeftShoulder": jpos("joint_074"),
        "LeftArm": jpos("joint_075"),
        "LeftForeArm": jpos("joint_076"),
        "LeftHand": jpos("joint_077"),
        "RightShoulder": jpos("joint_038"),
        "RightArm": jpos("joint_039"),
        "RightForeArm": jpos("joint_040"),
        "RightHand": jpos("joint_041"),
        "LeftUpLeg": jpos("joint_002"),
        "LeftLeg": jpos("joint_003"),
        "LeftFoot": jpos("joint_004"),
        "LeftToe": jpos("joint_008"),
        "RightUpLeg": jpos("joint_018"),
        "RightLeg": jpos("joint_019"),
        "RightFoot": jpos("joint_020"),
        "RightToe": jpos("joint_024"),
    }


def _retarget_single_bvh(
    target_arm,
    role_to_bone: dict[str, str],
    tgt_rest_frames: dict[str, Matrix],
    tgt_rest_bone_world: dict[str, Matrix],
    tgt_hip_rest_z: float,
    bvh_path: Path,
    clip_name: str,
) -> bpy.types.Action:
    existing = set(bpy.data.objects[:])
    bpy.ops.import_anim.bvh(filepath=str(bvh_path), global_scale=0.01, axis_forward="-Z", axis_up="Y")
    bvh_arm = next(o for o in bpy.data.objects if o not in existing and o.type == "ARMATURE")
    bvh_action = bvh_arm.animation_data.action
    f_start = int(round(bvh_action.frame_range[0]))
    f_end = int(round(bvh_action.frame_range[1]))

    scene = bpy.context.scene
    scene.render.fps = 24
    scene.frame_start = f_start
    scene.frame_end = f_end

    if not target_arm.animation_data:
        target_arm.animation_data_create()
    action = bpy.data.actions.new(name=clip_name)
    target_arm.animation_data.action = action

    # Ensure quaternion mode on all driven pose bones
    for role in ORDERED_ROLES:
        bname = role_to_bone.get(role)
        if bname:
            pb = target_arm.pose.bones[bname]
            pb.rotation_mode = "QUATERNION"
            pb.location = Vector((0.0, 0.0, 0.0))
            pb.rotation_quaternion = Quaternion((1.0, 0.0, 0.0, 0.0))

    # Measure source leg height at frame 1 for vertical hip delta scaling
    scene.frame_set(f_start)
    bpy.context.view_layer.update()
    pts0 = _extract_bvh_frame_points(bvh_arm)
    src_foot_z0 = min(pts0["LeftFoot"].z, pts0["RightFoot"].z)
    src_hip_h0 = max(0.3, pts0["Hips"].z - src_foot_z0)
    z_scale = tgt_hip_rest_z / src_hip_h0

    mw_tgt = target_arm.matrix_world
    mw_tgt_inv = mw_tgt.inverted()
    prev_quats: dict[str, Quaternion] = {}

    for f in range(f_start, f_end + 1):
        scene.frame_set(f)
        bpy.context.view_layer.update()
        src_pts = _extract_bvh_frame_points(bvh_arm)
        src_frames = _compute_role_frames_from_positions(src_pts)

        # Compute hierarchical target world rotations
        for role in ORDERED_ROLES:
            bname = role_to_bone.get(role)
            if not bname or role not in src_frames or role not in tgt_rest_frames:
                continue
            pb = target_arm.pose.bones[bname]

            # Desired world 3x3 rotation of target bone
            desired_world_3 = src_frames[role] @ tgt_rest_frames[role].inverted() @ tgt_rest_bone_world[role]

            # Convert desired world 3x3 into armature-space matrix for pose bone
            desired_arm_3 = mw_tgt_inv.to_3x3() @ desired_world_3

            if pb.parent:
                parent_arm_3 = pb.parent.matrix.to_3x3()
                rest_rel_3 = pb.parent.bone.matrix_local.to_3x3().inverted() @ pb.bone.matrix_local.to_3x3()
                local_3 = (parent_arm_3 @ rest_rel_3).inverted() @ desired_arm_3
            else:
                local_3 = pb.bone.matrix_local.to_3x3().inverted() @ desired_arm_3

            q = local_3.to_quaternion().normalized()
            if role in prev_quats and prev_quats[role].dot(q) < 0.0:
                q = -q
            prev_quats[role] = q.copy()
            pb.rotation_quaternion = q
            pb.keyframe_insert(data_path="rotation_quaternion", frame=f)

            if role == "Hips":
                # Subtle vertical hip bob / jump / crouch / collapse scaled to target stature
                dz = (src_pts["Hips"].z - pts0["Hips"].z) * z_scale
                # Convert world Z delta into bone-local space
                delta_arm = mw_tgt_inv.to_3x3() @ Vector((0.0, 0.0, dz))
                delta_local = pb.bone.matrix_local.to_3x3().inverted() @ delta_arm
                pb.location = delta_local
                pb.keyframe_insert(data_path="location", frame=f)

            bpy.context.view_layer.update()

    # Remove temporary BVH armature & its action
    bpy.data.objects.remove(bvh_arm, do_unlink=True)
    if bvh_action and bvh_action.users == 0:
        bpy.data.actions.remove(bvh_action)
    return action


def _export_glb(target_arm, meshes, out_path: Path, export_all_nla: bool = False, image_format: str = "AUTO") -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    bpy.ops.object.select_all(action="DESELECT")
    target_arm.select_set(True)
    for m in meshes:
        m.select_set(True)
    bpy.context.view_layer.objects.active = target_arm

    bpy.ops.export_scene.gltf(
        filepath=str(out_path),
        export_format="GLB",
        use_selection=True,
        export_animations=True,
        export_animation_mode="NLA_TRACKS" if export_all_nla else "ACTIVE_ACTIONS",
        export_nla_strips=export_all_nla,
        export_bake_animation=True,
        export_force_sampling=True,
        export_frame_range=True,
        export_skins=True,
        export_materials="EXPORT",
        export_image_format=image_format,
    )


def main() -> int:
    argv = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
    parser = argparse.ArgumentParser()
    parser.add_argument("--rig", required=True, help="Path to rigged FBX or GLB")
    parser.add_argument("--bvh", help="Single BVH input file")
    parser.add_argument("--out", help="Single GLB output file")
    parser.add_argument("--clip-name", default="animation")
    parser.add_argument("--bvh-dir", help="Directory of BVH files for batch retargeting")
    parser.add_argument("--out-dir", help="Directory for per-clip animated GLBs")
    parser.add_argument("--combined-out", help="Optional single multi-clip animated GLB")
    args = parser.parse_args(argv)

    _clean_scene()
    rig_path = Path(args.rig)
    target_arm, meshes = _import_rig(rig_path)
    role_to_bone = _resolve_target_bones(target_arm)
    print(f"[retarget] Loaded rig {rig_path.name}: {len(target_arm.data.bones)} bones, mapped {len(role_to_bone)}/{len(ORDERED_ROLES)} roles")
    if len(role_to_bone) < 12:
        raise RuntimeError(f"Too few mapped roles ({len(role_to_bone)}): {role_to_bone}")

    tgt_rest_pts = _extract_target_rest_points(target_arm, role_to_bone)
    tgt_rest_frames = _compute_role_frames_from_positions(tgt_rest_pts)
    tgt_rest_bone_world = {
        role: (target_arm.matrix_world @ target_arm.data.bones[bname].matrix_local).to_3x3()
        for role, bname in role_to_bone.items()
    }
    foot_z = min(tgt_rest_pts["LeftFoot"].z, tgt_rest_pts["RightFoot"].z)
    tgt_hip_rest_z = max(0.3, tgt_rest_pts["Hips"].z - foot_z)

    if args.bvh and args.out:
        bvh_path = Path(args.bvh)
        out_path = Path(args.out)
        _retarget_single_bvh(
            target_arm, role_to_bone, tgt_rest_frames, tgt_rest_bone_world, tgt_hip_rest_z, bvh_path, args.clip_name
        )
        _export_glb(target_arm, meshes, out_path, export_all_nla=False)
        print(f"[retarget] Exported single clip -> {out_path} ({out_path.stat().st_size} bytes)")
        return 0

    if args.bvh_dir and args.out_dir:
        bvh_files = sorted(Path(args.bvh_dir).glob("*.bvh"))
        out_dir = Path(args.out_dir)
        out_dir.mkdir(parents=True, exist_ok=True)
        actions: list[tuple[str, bpy.types.Action]] = []
        for idx, bvh_path in enumerate(bvh_files, 1):
            clip_name = bvh_path.stem
            act = _retarget_single_bvh(
                target_arm, role_to_bone, tgt_rest_frames, tgt_rest_bone_world, tgt_hip_rest_z, bvh_path, clip_name
            )
            # Push single track temporarily so glTF animation name matches clip_name exactly
            target_arm.animation_data.action = None
            for track in list(target_arm.animation_data.nla_tracks):
                target_arm.animation_data.nla_tracks.remove(track)
            trk = target_arm.animation_data.nla_tracks.new()
            trk.name = clip_name
            strip = trk.strips.new(clip_name, int(act.frame_range[0]), act)
            strip.name = clip_name

            out_glb = out_dir / f"{clip_name}.glb"
            _export_glb(target_arm, meshes, out_glb, export_all_nla=True, image_format="WEBP")
            actions.append((clip_name, act))
            print(f"[retarget] [{idx}/{len(bvh_files)}] {clip_name} -> {out_glb.name} ({out_glb.stat().st_size} bytes)", flush=True)

        if args.combined_out and actions:
            # Push all actions onto separate NLA tracks for a single multi-clip game-ready GLB
            target_arm.animation_data.action = None
            for track in list(target_arm.animation_data.nla_tracks):
                target_arm.animation_data.nla_tracks.remove(track)
            for clip_name, act in actions:
                trk = target_arm.animation_data.nla_tracks.new()
                trk.name = clip_name
                strip = trk.strips.new(clip_name, int(act.frame_range[0]), act)
                strip.name = clip_name
            combined_path = Path(args.combined_out)
            _export_glb(target_arm, meshes, combined_path, export_all_nla=True, image_format="WEBP")
            print(f"[retarget] Exported combined multi-clip GLB ({len(actions)} clips) -> {combined_path} ({combined_path.stat().st_size} bytes)", flush=True)
        return 0

    raise ValueError("Provide either (--bvh and --out) or (--bvh-dir and --out-dir)")


if __name__ == "__main__":
    raise SystemExit(main())
