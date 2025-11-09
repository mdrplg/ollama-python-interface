from pathlib import Path
from rich.console import Console
from rich.markdown import Markdown
from os import  environ as Env
from prompt_toolkit import prompt
from sys import stdin
import termios
import tty
from json import loads, dumps
from prompt_toolkit.shortcuts import choice
from datetime import datetime, timedelta

QWEN_UPLOAD = "upload/"
QWEN_SAVES  = "chat_saves/"
criteria=lambda a,z : a.is_file() and (z and z in a.suffix)
listdir=lambda P,ext : [ modtime(p) for p in Path(P).iterdir() if criteria(p,ext) ]

def get_single_key():
  fd = stdin.fileno()
  old_settings = termios.tcgetattr(fd)
  try:
    # Set raw mode (no echo, no line buffering)
    tty.setraw(fd)
    # Read a single character
    ch = stdin.read(1)
  finally:
    # Restore terminal settings
    termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
  return ch

def interval_in_seconds(S):
  Now=datetime.now()
  When=Now-timedelta(seconds=S)
  return f" {When} "

modtime=lambda p : (p.name, interval_in_seconds(p.stat().st_atime) )

def find(lookfor,inhere):
  Indx=0
  p=0
  if lookfor[1] != "/":
    p=len(lookfor)
  try:
    q=inhere.index(lookfor)+p
    Indx=q
  except Exception as e:
      Indx=0
  return Indx

def thinking(V):
  btag="<think>"
  etag="</think>"
  pe=len(etag)
  s=find(btag,V)
  e=find(etag,V)
  thought=V[s:e]
  cooment=V[e:]
  return {'thought':thought,'message':cooment}
  
def stream_file(file):
  Xcpf=Exception("No valid file name was entered")
  FullPath=None
  Xcpt=Exception(f"{file} does not exists")
  if len(file) > 0:
    Qp=Path(QWEN_UPLOAD)
    fp = Qp.joinpath(file)
    if fp.exists() :
      FullPath = fp 
    else: 
      raise Xcpt
  else:
    raise Xcpf
  return FullPath.read_text()

def find_X(fromDir,ext=None):
 Opt=listdir(fromDir,ext)
 return choice(message="Choose a conversation history-- ",options=Opt)

def read_chat():
  fname = find_X(QWEN_SAVES,ext=".json")
  F=Path(QWEN_SAVES)/Path(fname).with_suffix(".json")
  txt = F.read_text()
  return loads(txt)



def line(Z,S=' '):
  Q = len(S)
  if Q == 1:
    return S.center(Z,S)
  else:
    L = Z // 2
    R =  Z - L
    return S[0].rjust(R,S[1])+S[1].ljust(L,S[0])
