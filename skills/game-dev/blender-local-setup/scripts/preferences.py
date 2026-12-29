"""Run in Blender background. Without an explicit configure flag, only inspect."""
import sys
import bpy

if not bpy.app.background:
    raise RuntimeError("Use Blender background mode with no working scene")
apply = "--" in sys.argv and sys.argv[sys.argv.index("--")+1:] == ["configure"]
name = "blender_mcp"
addons = bpy.context.preferences.addons
changed = False
if name not in addons:
    if not apply:
        raise RuntimeError("MCP add-on not enabled")
    if bpy.ops.preferences.addon_enable(module=name) != {"FINISHED"}:
        raise RuntimeError("Could not enable MCP add-on")
    changed = True
prefs = addons[name].preferences
if (prefs.bind_address != "127.0.0.1" or prefs.port != 9876 or
        prefs.allow_remote_connections or prefs.auto_start_server or prefs.telemetry_consent):
    if not apply:
        raise RuntimeError("Review MCP preferences")
    prefs.bind_address = "127.0.0.1"
    prefs.port = 9876
    prefs.allow_remote_connections = False
    prefs.auto_start_server = False
    prefs.telemetry_consent = False
    changed = True
if changed and bpy.ops.wm.save_userpref() != {"FINISHED"}:
    raise RuntimeError("Could not save Blender preferences")
print("Blender", bpy.app.version_string, "local MCP preferences OK", "changed", changed)
