#!.ve14/bin/python
"""
Qwen3 Chat Interface
A beautiful terminal chat interface for Ollama-hosted Qwen models
Uses Rich for pretty output and prompt_toolkit for smart input
"""
import sys 
import importlib.util
from pathlib import Path

def import_local(module_name):
    module_path = f"qwen/{module_name}/__init__.py"
    spec = importlib.util.spec_from_file_location(module_name, module_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

from rich.console import Console
from interface import main
#main = import_local('interface').main

if __name__ == "__main__":
  # Initialize
  try:
      Qonsole = Console()
      main(Qonsole)
  except Exception as e:
      Qonsole.print(f"\n[bold red]Fatal error:[/bold red] {e}")
      exit(1)




