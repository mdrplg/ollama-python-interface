from os import getenv
from sys import path
path.append(f"{getenv("ollama")}/qwen")
from rich.markdown import Markdown
from rich.console import Console
from pathlib import Path
from utool import read_chat, thinking

Triplet=read_chat()
TimeStamp=Triplet['timestamp']
ModelName=Triplet['model']
ChatList=Triplet['conversation']

Con=Console()
Con.print(Markdown(f"## Model for Coversation {TimeStamp}:"))
Con.print(Markdown(f"# ........{ModelName}......."))
icon_host="🤖"
icon_guest="🤔"
for chat in ChatList:
  i = icon_host if  'assistant' in chat['role'].lower() else icon_guest if 'user' in chat['role'].lower()   else ''
  Thinx=chat['content']
  pstr=f"{i} :\n {thinking(Thinx)['message']}"
  Con.print(Markdown(pstr))
