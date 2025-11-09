from utool import thinking
from pathlib import Path
from json import loads, load
from rich.console import Console

V="""<think>
Okay, the user has been working with PyTorch and wants to share their code with a coding LLM or an MOE (Maybe Model of Models) for collaboration, explanation, or optimization. They mentioned using Ollama but are aware of its limitations, especially regarding context management. They’re okay with chunking the code and using the interface to upload it. They also thanked me, so I need to respond politely and offer further help.

First, I should acknowledge their thanks and confirm that they’re on the right track with chunking. Maybe mention that chunking is a good approach given Ollama's context limits. Also, offer assistance if they need help formatting their code or writing prompts. Maybe suggest examples of prompts they can use. I should keep the tone encouraging and supportive, letting them know I'm here to help if they run into issues. Avoid technical jargon unless necessary, and make sure the response is clear and concise.
</think>

You're welcome! 🚀  
Chunking the code is a smart approach — it’s the best way to work around Ollama’s context limits while still getting meaningful feedback. If you ever need help formatting your code, writing prompts, or even debugging specific parts, just let me know. I’ll be here to help you navigate the PyTorch-LLM collaboration!  

Happy coding! 🧠✨  
(Qwen: *winking*)
"""
cx=Console()
Y=thinking(V)
(think,message)=Y if Y else ('','')

if len(message)>0:
  cx.print(message)
else:
  btag="<think>"
  etag="</think>"
  bl=len(btag)
  el=len(etag)
  s=V.index(btag)
  e=V.index(etag)
  thought=V[bl:e]
  cooment=V[e+el:]
  cx.print(f"[bold yellow]{thought}[/bold yellow]\n\n[bold green]{cooment}[/bold green]")
  
"""
cs=Path("chat_saves")
D = [ p for p in cs.iterdir() ]
latest=D[-1]
P=None
with latest.open("r") as l:
  P = load(l)
mad=f"😡{'v':^80}😡"
ded=f"💩{'^':^80}💩"
Xon=[]
for i in P['conversation']:
  if i['role'] == 'assistant':
    Xon.append(i['content'])

for n,t in enumerate(Xon):
  print(t)
  x=thinking(t)
  h = x[0] if x else f"{mad}"
  m = x[1] if x and len(x)>1 else f"{ded}"
  print(f"{n:080}")
  print(h)
  print(f"{n:080}")
  print(m)
"""  




