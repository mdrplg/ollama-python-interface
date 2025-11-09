from collections import namedtuple
from pathlib import Path

chats="/home/mdrplg/qwen/chat_saves/"
chat20251102="chat20251102_224450.txt"

Procedures={}

def _oops_damned_api_(ftxt):
  ChatFile=Path(chats) / ftxt
  Inside=ChatFile.read_text()
  return Inside

Procedures['spex1102']=lambda file: _oops_damned_api_(file)

