#!.ve14/bin/python
from rich.console import Console
from utool import find_X as find_chat, read_chat
from pathlib import Path

if __name__=="__main__":
  myConsole=Console()
  save_dir="chat_saves" if Path("chat_saves").exists() else ""
  found = find_chat(save_dir,myConsole)
  chat_file=f"{save_dir}/{found}"
  myConsole.print(chat_file)
  thatChat = read_chat(chat_file)
  myConsole.print(thatChat)
