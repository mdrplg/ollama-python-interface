from collections import namedtuple
from pathlib import Path
from utool import 
chats="/home/mdrplg/qwen/chat_saves/"


Procedures={}

def _oops_damned_api_(ftxt):
  ChatFile=Path(chats) / ftxt
  Inside=ChatFile.read_txt()
  return Inside

Procedures['spex1102']=lambda file: _oops_damned_api(file)

