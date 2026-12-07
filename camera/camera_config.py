"""Load this computer's camera configuration from config/camera.yaml."""
from pathlib import Path

import yaml

from camera_source import CameraSource

CONFIG_PATH = Path("config/camera.yaml")
EXAMPLE_PATH = Path("config/camera.example.yaml")


def load_camera_config(path=CONFIG_PATH):
    """Read the config file. Returns (active source, settings dictionary)."""
    path = Path(path)
    if not path.exists():
        print(f"Config file not found: {path}")
        print(f"Create it by copying {EXAMPLE_PATH} to {path}, then edit the copy.")
        raise SystemExit

    with open(path) as f:
        config = yaml.safe_load(f)

    active = config["active"]
    sources = config["sources"]
    if active not in sources:
        print(f"Active source '{active}' is not in the sources list: {list(sources)}")
        raise SystemExit

    settings = config.get("settings", {})
    return sources[active], settings


def camera_from_config(path=CONFIG_PATH):
    """Build a CameraSource from the config file, ready to open()."""
    source, settings = load_camera_config(path)
    return CameraSource(
        source,
        width=settings.get("width", 1280),
        height=settings.get("height", 720),
        fps=settings.get("fps", 30),
        loop=settings.get("loop", False),
    )