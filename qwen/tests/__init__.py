from rich.console import Console
from collections import namedtuple
TestPacket=namedtuple('TestPacket', ['name', 'test_func'])
from rebase import import_local
thinking import_local('utool').thinking
QWEN_TESTRESPONSE="""<think>
Okay, the user has been working with PyTorch and wants to share their code with a coding LLM or an MOE (Maybe Model of Models) for collaboration, explanation, or optimization. They mentioned using Ollama but are aware of its limitations, especially regarding context management. They’re okay with chunking the code and using the interface to upload it. They also thanked me, so I need to respond politely and offer further help.

First, I should acknowledge their thanks and confirm that they’re on the right track with chunking. Maybe mention that chunking is a good approach given Ollama's context limits. Also, offer assistance if they need help formatting their code or writing prompts. Maybe suggest examples of prompts they can use. I should keep the tone encouraging and supportive, letting them know I'm here to help if they run into issues. Avoid technical jargon unless necessary, and make sure the response is clear and concise.
</think>

You're welcome! 🚀  
Chunking the code is a smart approach — it’s the best way to work around Ollama’s context limits while still getting meaningful feedback. If you ever need help formatting your code, writing prompts, or even debugging specific parts, just let me know. I’ll be here to help you navigate the PyTorch-LLM collaboration!  

Happy coding! 🧠✨  
(Qwen: *winking*)
"""

def test_thinking():
  V=QWEN_TESTRESPONSE
  cx=Console()
  Y=thinking(V)
  cx.print(Y['message'])

def test_read_chat():
  cx=Console()
  chat=read_chat(cx)
  cx.print(chat)

def init_testQue():
  testQue=[]
  testQue.append(TestPacket(name='test_thinking', test_func=test_thinking))
  testQue.append(TestPacket(name='test_read_chat', test_func=test_read_chat))
  return testQue

if __name__=='__main__':
  testQue=init_testQue()
  for test in testQue:
    print(f'Running test: {test.name}')
    test.test_func()
  

  
