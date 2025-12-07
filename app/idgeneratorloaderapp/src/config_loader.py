from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any, Dict

import yaml


def load_config(config_dir: str = "config") -> Dict[str, Any]:
    """
    Loads logging configuration from YAML or JSON.
    Prefers YAML if both exist.
    """
    print(Path(config_dir))
    dir_path = os.path.dirname(os.path.realpath(__file__))
    print(dir_path)
    print(Path(dir_path) / Path(config_dir))
    cfg_path_yaml2 = Path(dir_path) / Path(config_dir / Path("logging.yaml"))
    cfg_path_json2 = Path(dir_path) / Path(config_dir) / Path("logging.json")

    # config_path_yaml = Path(config_dir) / "logging.yaml"
    # config_path_json = Path(config_dir) / "logging.json"

    # if config_path_yaml.exists():
    if cfg_path_yaml2.exists():
        # with config_path_yaml.open("r", encoding="utf-8") as f:
        with cfg_path_yaml2.open("r", encoding="utf-8") as f:
            print("loading yaml config file")
            return yaml.safe_load(f)

    # if config_path_json.exists():
    #     with config_path_json.open("r", encoding="utf-8") as f:
    if cfg_path_json2.exists():
        # with config_path_yaml.open("r", encoding="utf-8") as f:
        with cfg_path_json2.open("r", encoding="utf-8") as f:
            print("loading json config file")
            return json.load(f)

    raise FileNotFoundError("No logging.yaml or logging.json found in 'config/'")

