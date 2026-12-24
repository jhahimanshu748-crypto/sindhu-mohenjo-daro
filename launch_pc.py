#!/usr/bin/env python3
"""
Sindhu: Rise of Mohenjo-daro — 1-Click PC Desktop Launcher
Starts a local static server for `game/` (required for ES modules & WebGL textures)
and opens the game in a dedicated standalone PC window (Chrome/Edge App Mode)
with persistent local save profile in %LOCALAPPDATA%\SindhuMohenjoDaroPC.
"""

from __future__ import annotations

import argparse
import functools
import http.server
import mimetypes
import os
import shutil
import socket
import socketserver
import subprocess
import sys
import threading
import time
import webbrowser
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent
GAME_DIR = ROOT_DIR / "game"

# Ensure strict modern web MIME types (especially .js/.mjs on Windows registry quirks)
mimetypes.add_type("application/javascript", ".js")
mimetypes.add_type("application/javascript", ".mjs")
mimetypes.add_type("application/json", ".json")
mimetypes.add_type("application/manifest+json", ".webmanifest")
mimetypes.add_type("audio/ogg", ".ogg")
mimetypes.add_type("audio/wav", ".wav")
mimetypes.add_type("image/png", ".png")


class GameHttpHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self) -> None:
        self.send_header("Cache-Control", "no-store")
        self.send_header("Cross-Origin-Opener-Policy", "same-origin")
        super().end_headers()

    def guess_type(self, path: str) -> str:
        ext = Path(path).suffix.lower()
        overrides = {
            ".js": "application/javascript; charset=utf-8",
            ".mjs": "application/javascript; charset=utf-8",
            ".css": "text/css; charset=utf-8",
            ".html": "text/html; charset=utf-8",
            ".json": "application/json; charset=utf-8",
            ".webmanifest": "application/manifest+json; charset=utf-8",
            ".png": "image/png",
            ".ogg": "audio/ogg",
            ".wav": "audio/wav",
            ".svg": "image/svg+xml",
        }
        if ext in overrides:
            return overrides[ext]
        return super().guess_type(path)

    def log_message(self, format: str, *args) -> None:
        pass


class ThreadedTCPServer(socketserver.ThreadingMixIn, socketserver.TCPServer):
    allow_reuse_address = True
    daemon_threads = True


def find_free_port(preferred: int = 8045) -> int:
    for p in range(preferred, preferred + 40):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            try:
                s.bind(("127.0.0.1", p))
                return p
            except OSError:
                continue
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return int(s.getsockname()[1])


def find_desktop_browser() -> str | None:
    local_app = os.environ.get("LOCALAPPDATA", "")
    prog = os.environ.get("PROGRAMFILES", r"C:\Program Files")
    prog86 = os.environ.get("PROGRAMFILES(X86)", r"C:\Program Files (x86)")

    candidates = [
        Path(prog) / "Google" / "Chrome" / "Application" / "chrome.exe",
        Path(prog86) / "Google" / "Chrome" / "Application" / "chrome.exe",
        Path(local_app) / "Google" / "Chrome" / "Application" / "chrome.exe",
        Path(prog86) / "Microsoft" / "Edge" / "Application" / "msedge.exe",
        Path(prog) / "Microsoft" / "Edge" / "Application" / "msedge.exe",
    ]
    for path in candidates:
        if path.is_file():
            return str(path)
    for name in ("google-chrome", "chromium", "chromium-browser", "microsoft-edge"):
        found = shutil.which(name)
        if found:
            return found
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description="Launch Sindhu: Rise of Mohenjo-daro on PC")
    parser.add_argument("--port", type=int, default=0, help="Port to bind on 127.0.0.1")
    parser.add_argument("--no-launch", action="store_true", help="Serve only without opening a browser window")
    args = parser.parse_args()

    if not (GAME_DIR / "index.html").is_file():
        print(f"ERROR: Could not find game/index.html at {GAME_DIR}", file=sys.stderr)
        return 1

    port = args.port or find_free_port(8045)
    handler = functools.partial(GameHttpHandler, directory=str(GAME_DIR))
    httpd = ThreadedTCPServer(("127.0.0.1", port), handler)
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()

    url = f"http://127.0.0.1:{port}/index.html"
    print("=" * 60)
    print("  Sindhu: Rise of Mohenjo-daro (3D PC Edition)")
    print("=" * 60)
    print(f"  Server running at: {url}")
    print("  PC Controls:")
    print("    WASD / Arrows : Walk   | Shift : Sprint")
    print("    F / Mouse     : FPS Mouse-Look (or drag canvas)")
    print("    E / Left-Click: Interact / Talk / Harvest / Shop")
    print("    O : Doors   T : Sunlight   V : 1st/3rd Camera")
    print("    M : Map     B / I : Bag    J : Journal")
    print("=" * 60)

    if args.no_launch:
        try:
            while True:
                time.sleep(0.5)
        except KeyboardInterrupt:
            httpd.shutdown()
        return 0

    browser = find_desktop_browser()
    if browser:
        profile_root = Path(os.environ.get("LOCALAPPDATA") or (Path.home() / ".sindhu_pc")) / "SindhuMohenjoDaroPC"
        profile_root.mkdir(parents=True, exist_ok=True)
        cmd = [
            browser,
            f"--app={url}",
            "--window-size=1280,760",
            f"--user-data-dir={profile_root}",
            "--no-first-run",
            "--disable-features=TranslateUI",
        ]
        print("Opening dedicated desktop game window...")
        print("(Closing the game window will automatically stop this server.)\n")
        proc = subprocess.Popen(cmd)
        try:
            proc.wait()
        except KeyboardInterrupt:
            proc.terminate()
    else:
        print("Opening in your default web browser...")
        print("Press Ctrl+C in this window when finished playing.\n")
        webbrowser.open(url)
        try:
            while True:
                time.sleep(0.5)
        except KeyboardInterrupt:
            pass

    httpd.shutdown()
    print("Game closed cleanly.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
