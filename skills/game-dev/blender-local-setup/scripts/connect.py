import bpy
p=bpy.context.preferences.addons['blender_mcp'].preferences
if p.allow_remote_connections or p.bind_address!='127.0.0.1' or p.port!=9876:
    raise RuntimeError("Check Blender MCP loopback settings")
if bpy.ops.blendermcp.start_server()!={'FINISHED'}:
    raise RuntimeError("MCP start failed")
print("Blender MCP listening on loopback",flush=True)
