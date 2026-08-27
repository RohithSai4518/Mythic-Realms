"""
Retro Snake Deluxe - Main Launcher
==================================
Runs the desktop GUI application or starts the web server.
"""

import sys

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--web":
        from snake_game.web_server import run_snake_web_server
        run_snake_web_server(8080)
    else:
        try:
            from snake_game.desktop_app import launch_desktop
            launch_desktop()
        except Exception:
            from snake_game.web_server import run_snake_web_server
            run_snake_web_server(8080)
