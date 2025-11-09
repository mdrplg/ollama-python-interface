import ollama
from prompt_toolkit.shortcuts import choice
from datetime import datetime
import math
"""

details=ModelDetails(parent_model='', format='gguf', family='qwen3', families=['qwen3'], parameter_size='8.2B', quantization_level='Q4_K_M')
result = choice(
message="Please choose a modek:", 
options=[
("pizza", "Pizza with mushrooms"),
("salad", "Salad with tomato"),
("

Model(model='qwen3:8b', =datetime.datetime(2025, 9, 26, 18, 21, 11, 908566, tzinfo=TzInfo(-25200)), digest='500a1f067a9f782620b40bee6f7b0c89e17ae61f686b92c24933e4ca4b2b8b41',=5225388164, details=ModelDetails(parent_model='', format='gguf', family='qwen3',=['qwen3'], ='8.2B', ='Q4_K_M'))

"""

def choose_model():
  P="_ KMBT"
  Today=datetime.now()
  Rows=[]
  Models = ollama.list().models
  for m in Models:
    ModelName=m['model']
    Size=m['size']
    Parameters=m['details']['parameter_size']
    Quanta=m['details']['quantization_level']
    d,r=divmod(math.log2(Size),10)
    H=math.floor(d)
    N=math.pow(r,2)
    Bytes=f"{N:.2,} {P[H]}B"
    Rows.append( (ModelName,f"{ModelName}, a {Quanta} model with {Parameters} parameters at {Bytes}.") )
  return choice(message="Choose: ",options=Rows, default=ModelName)
  
  
