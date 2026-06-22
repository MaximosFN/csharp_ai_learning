"""Build and packaging scripts for CineVault."""

from __future__ import annotations

import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path


def clean_build() -> None:
    """Clean build artifacts."""
    dirs = ["dist", "build", "*.egg-info", "__pycache__"]
    for d in dirs:
        for path in Path(".").glob(d):
            if path.is_dir():
                shutil.rmtree(path)
                print(f"Removed {path}")
    print("Clean complete")


def run_lint() -> None:
    """Run linting checks."""
    commands = [
        [sys.executable, "-m", "ruff", "check", "app/", "tests/"],
        [sys.executable, "-m", "ruff", "format", "--check", "app/", "tests/"],
    ]
    for cmd in commands:
        result = subprocess.run(cmd, capture_output=True, text=True)
        if result.returncode != 0:
            print(f"FAIL: {' '.join(cmd)}")
            print(result.stdout)
            print(result.stderr)
            sys.exit(1)
    print("Lint checks passed")


def run_typecheck() -> None:
    """Run type checking."""
    result = subprocess.run(
        [sys.executable, "-m", "mypy", "app/", "--ignore-missing-imports"],
        capture_output=True, text=True,
    )
    if result.returncode != 0:
        print("Type check failed:")
        print(result.stdout)
        sys.exit(1)
    print("Type checks passed")


def run_tests() -> None:
    """Run test suite."""
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "app/tests/", "-v", "--tb=short", "-x"],
        capture_output=False,
    )
    if result.returncode != 0:
        print("Tests failed")
        sys.exit(1)
    print("Tests passed")


def build_wheel() -> None:
    """Build Python wheel."""
    clean_build()
    result = subprocess.run(
        [sys.executable, "-m", "build"],
        capture_output=True, text=True,
    )
    if result.returncode != 0:
        print("Build failed:")
        print(result.stderr)
        sys.exit(1)
    print("Wheel built successfully")
    for f in Path("dist").glob("*.whl"):
        print(f"  {f}")


def create_desktop_entry() -> None:
    """Create Linux desktop entry file."""
    if platform.system() != "Linux":
        print("Desktop entry only created on Linux")
        return

    desktop_content = f"""[Desktop Entry]
Type=Application
Name=CineVault
Comment=Movie Library Application
Exec={sys.executable} -m app.main gui
Icon=cinevault
Terminal=false
Categories=AudioVideo;Video;Player;
"""
    desktop_path = Path.home() / ".local/share/applications/cinevault.desktop"
    desktop_path.parent.mkdir(parents=True, exist_ok=True)
    desktop_path.write_text(desktop_content)
    print(f"Desktop entry created: {desktop_path}")


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="CineVault build scripts")
    parser.add_argument("command", choices=["clean", "lint", "typecheck", "test", "build", "desktop"])
    args = parser.parse_args()

    commands = {
        "clean": clean_build,
        "lint": run_lint,
        "typecheck": run_typecheck,
        "test": run_tests,
        "build": build_wheel,
        "desktop": create_desktop_entry,
    }
    commands[args.command]()
