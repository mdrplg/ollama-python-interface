from sys import argv
from pathlib import Path
from models import choose_model
from prommpt_toolkit import prompt
import ollama
MESSAGE=""
old_message="""
Hello my friend Qwen. You yapped about you not being a friend when I got you on VSCode copilot. In the json packet sent off to the
api, there are a couple of lists I think the might be 'message' which is like 'role':'system','prompt':'you're a friend called Qwen'...
I was disappointed that the system didn't know me. Then I realized that I wasn't on this system. I was submitting to VSCode copilot. Who
 knows how they set that up? Besides, I'm not sure if I have stuff configured so 'you' the qwen3:8b LLM running on my server does 'know'
 me, role:'???', I really don't know what it is set at just now. It is a stretch of the concept of knowing to apply that to an LLM, but
as I have said before, how do WE even know that we know? That gave David Hume, and Bishop Berkely, his nemesis, and generations of philo
sphers before and after him, a bit of a headache. Anybody that thinks they can answer those existential *qwen*stions. (see what I did th
ere?) is wrong. My basic religio-philosophical outlook to meta-physics and epistimology -- Militant Agnostic : "I don't know and NEIHER
DO YOU!! 😠
"""
_message=""

if len(argv) > 1:
  MessageFile=Path($1)
  if MessageFile.exests():
    imp_message=file_message=MessageFile.read_text()

while len(_message)==0
  if len(_message) == 0:
    if 'YES' in =prompt("Use stored message?  'YES' [Enter]  or press [Enter] for NO ==> ")
      _message=
    
    
  else
