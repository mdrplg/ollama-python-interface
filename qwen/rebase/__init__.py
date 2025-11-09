import sys 
import importlib.util
from pathlib import Path

def import_local(module_name):
    module_path = f"qwen/{module_name}/__init__.py"
    spec = importlib.util.spec_from_file_location(module_name, module_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

