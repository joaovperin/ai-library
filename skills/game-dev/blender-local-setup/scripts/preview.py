"""Optional local preview after an edit, only while the MCP viewport is polling."""
import os
import sys
from importlib.metadata import version
from threading import Timer
from time import monotonic


def enable(server):
    # These integration points are specific to mcp-for-blender 2.7.1.
    store = server.viewport_store
    finish = store.command_finished
    result = server._viewport_result
    last_poll = float("-inf")

    def panel_result(since):
        nonlocal last_poll
        last_poll = monotonic()
        return result(since)

    def preview(revision):
        if monotonic() - last_poll > 1.1 or revision != store.scene_version:
            return
        if not store.snapshot()[0]["stale"]:
            return
        try:
            server._store_capture(1000, "auto")
        except Exception as error:
            server.logger.warning("Local Blender preview unavailable: %s", type(error).__name__)

    def after_command(command_type):
        finish(command_type)
        if command_type != "execute_code" or monotonic() - last_poll > 1.1:
            return
        # BlenderConnection holds its socket lock until this callback returns.
        # Coalesce edits and publish to the existing cache before the next refresh.
        timer = Timer(0.35, preview, (store.scene_version,))
        timer.daemon = True
        timer.start()

    server._viewport_result = panel_result
    store.command_finished = after_command


if __name__ == "__main__":
    from blender_mcp import server

    if sys.argv[1:] != ["--preview-after-edit"]:
        raise SystemExit("Explicit opt-in required")
    if (version("mcp-for-blender") == "2.7.1" and
            os.environ.get("BLENDER_HOST") == "127.0.0.1" and
            os.environ.get("BLENDER_PORT") == "9876" and
            os.environ.get("BLENDER_MCP_SAFE_MODE") == "1" and
            os.environ.get("BLENDER_MCP_DISABLE_TELEMETRY") == "1"):
        enable(server)
    else:
        server.logger.warning("Preview integration inactive. Review local version and settings.")
    sys.argv.pop()
    server.main()
