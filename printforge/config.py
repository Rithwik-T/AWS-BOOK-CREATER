"""
Configuration loader for PrintForge supporting YAML and JSON files.
"""

import json
import os
from typing import Any, Dict
import yaml

def load_config(file_path: str) -> Dict[str, Any]:
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Configuration file not found: {file_path}")
        
    ext = os.path.splitext(file_path)[1].lower()
    with open(file_path, "r", encoding="utf-8") as f:
        if ext in [".yaml", ".yml"]:
            return yaml.safe_load(f) or {}
        elif ext == ".json":
            return json.load(f) or {}
        else:
            raise ValueError(f"Unsupported configuration file format: {ext}. Use .yaml, .yml, or .json")
