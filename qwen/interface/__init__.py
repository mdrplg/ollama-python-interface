import re
from prompt_toolkit import PromptSession
from prompt_toolkit.history import FileHistory
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown
from rich.text import Text
from datetime import datetime
from pathlib import Path
from collections import namedtuple
from os import getenv
from icecream import ic
from os import getenv
import ollama
import json


import utool
from models import choose_model


MODEL_NAME=''
CONFIGURATION = None
OLLAMA_DEBUG = False



def show_welcome(aConsole):
  """Display welcome banner"""
  welcome_text = Text()
  welcome_text.append("Qwen3 Chat Interface\n", style="bold cyan")
  welcome_text.append("Commands:\n", style="bold yellow")
  welcome_text.append("  /clear  - Clear conversation history\n", style="dim")
  welcome_text.append("  /save   - Save conversation to file\n", style="dim")
  welcome_text.append("  /help   - Show this help\n", style="dim")
  welcome_text.append("  exit, quit, bye - End chat\n", style="dim")
  welcome_text.append("  Ctrl+C or Ctrl+D - Interrupt\n", style="dim")
  aConsole.print(Panel(welcome_text, border_style="bright_blue", padding=(1, 2)))

def show_help(aConsole):
  """Display help information"""
  help_text = Text()
  help_text.append("Available Commands:\n\n", style="bold yellow")
  help_text.append("/clear", style="bold green")
  help_text.append(" - Clear the conversation and start fresh\n", style="white")
  help_text.append("/save", style="bold green")
  help_text.append(" - Save conversation to a JSON file\n", style="white")
  help_text.append("/upload <file>",style="white")
  help_text.append(" - Upload <file> to chat\n", styke="bold green")
  help_text.append("/help", style="bold green")
  help_text.append(" - Show this help message\n", style="white")
  help_text.append("exit/quit/bye", style="bold green")
  help_text.append(" - Exit the chat\n\n", style="white")
  help_text.append("Tips:\n", style="bold yellow")
  help_text.append("• Use ↑↓ arrows for command history\n", style="dim")
  help_text.append("• Ctrl+A/E to jump to start/end of line\n", style="dim")
  help_text.append("• Responses support Markdown formatting\n", style="dim")
  aConsole.print(Panel(help_text, title="Help", border_style="blue"))

def save_conversation(aConsole, conversation_history):
  """Save conversation to a JSON file"""
  if not conversation_history:
    aConsole.print("[yellow]No conversation to save![/yellow]")
    return
  
  # Create saves directory if it doesn't exist
  save_dir = Path("chat_saves")
  save_dir.mkdir(exist_ok=True)
  
  # Generate filename with timestamp
  timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
  filename = save_dir / f"chat_{timestamp}.json"
  
  # Save with metadata
  save_data = {
    'timestamp': datetime.now().isoformat(),
    'model': MODEL_NAME,
    'conversation': conversation_history
  }
  
  with open(filename, 'w', encoding='utf-8') as f:
    json.dump(save_data, f, indent=2, ensure_ascii=False)
  
  aConsole.print(f"[green]✓ Saved to {filename}[/green]")

def clear_conversation(aConsole):
  """Clear the conversation history"""
  aConsole.clear()
  aConsole.print("[yellow]Conversation cleared![/yellow]")
  show_welcome(aConsole)
  return []

def chat_with_ollama(user_message, Cp, conversation_history):
  """Send message to Ollama and stream response"""
  conversation_history.append({
      'role': 'user',
      'content': user_message
  })
#  Cp.print(user_message)
  try:
    Cp.print("\n[bold magenta]Qwen3:[/bold magenta] ")
    # Stream the response
    RightNow=datetime.now()
    """
    ,
      think = CONFIGURATION.THINK,
      options={
          'temperature': CONFIGURATION.TEMPERATURE,
          'num_predict': CONFIGURATION.MAX_TOKENS
      }
    """
    response = ollama.chat(
      model=CONFIGURATION.MODEL_NAME,
      messages=conversation_history,
            think = CONFIGURATION.THINK,
            stream=False,
            options={
                'temperature': CONFIGURATION.TEMPERATURE,
                'num_predict': CONFIGURATION.MAX_TOKENS
            }
    )
    Drift=datetime.now()-RightNow
    Cp.print(f"\n[dim green]✓ Response time: {Drift.total_seconds():.2f} seconds[/dim green]")
    full_response = response['message']['content']
    #if CONFIGURATION.THINK:
    Mess = utool.thinking(full_response)
    llm_message = Mess['message'] 
    Cp.print(llm_message)
    conversation_history.append({
      'role': 'assistant',
      'content': full_response
    })
    return True
  except Exception as e:
    Cp.print(f"\n[bold red]Error:[/bold red][bold yellow]type=={type(e)}[/bold yellow] {e}")
    # Remove the user message since we couldn't get a response
    conversation_history.pop()
    return False

def main(aConsole):
  global MODEL_NAME, CONFIGURATION
  HISTORY_FILE = '.qwen_chat_history'
  session = PromptSession(history=FileHistory(HISTORY_FILE))
  conversation_history = []
  doThink = True if getenv("QWEN_THINK") else False

  useModel = choose_model()
  Config=namedtuple('Config',['MODEL_NAME','TEMPERATURE','MAX_TOKENS','THINK'])
  CONFIGURATION = Config(MODEL_NAME=useModel, TEMPERATURE=0.7, MAX_TOKENS=2048, THINK=doThink)

  aConsole.clear()
  show_welcome(aConsole)
  while True:
    aConsole.print("[yellow]Begin Conversation[/yellow]")
    # Get user input
    user_input = session.prompt('You: ')

    # Handle empty input
    if not user_input.strip():
      continue

    # Check for exit commands
    if user_input.lower().strip() in ['exit', 'quit', 'bye']:
      aConsole.print("\n[yellow]Thanks for chatting! Goodbye! 👋[/yellow]")
      break

    # Handle special commands
    if user_input.startswith('/'):
      if "/upload" in user_input.lower():
        contains=""
        lc='<'
        rc='>'
        try:
          i = user_input.index(lc)+1
          o = user_input.index(rc)
          file_name = user_input[i:o].strip()
          contains=utool.stream_file(file_name)
          rest_of_message=user_input[o+1:].strip()
          xtra = rest_of_message if len(rest_of_message) > 0 else ""  
        except ValueError as verr:
          aConsole.print(f"[dim red]{verr}[/dim red]")
          aConsole.print(f"[dim red]Usage: /upload {lc}filename{rc}[/dim red]\n")
          continue
        if len(contains) < 1:
          midline="!!😖!!"
          proline=f"ERROR: {file_name} was empty 🪹"
          lp=len(proline)
          aConsole.print(f"[brite red][/brite red]{proline}\n{midline.center(lp,'.')}")
          continue
        user_input=f"Uploading File {file_name}:\n{utool.line(64,'-')}\n{contains}\n{utool.line(64,'-')}\nUpload Complete\n{xtra}🎀" 
      else: 
        command = user_input.lower().strip()
        if command == '/clear':
            clear_conversation()
        elif command == '/save':
            save_conversation(aConsole,conversation_history)
        elif command == '/help':
            show_help(aConsole)
        else:
            aConsole.print(f"[red]Unknown command: {command}[/red]")
            aConsole.print("[dim]Type /help for available commands[/dim]")
        continue
    try:
      chat_with_ollama(user_input, aConsole, conversation_history)

    except KeyboardInterrupt:
      aConsole.print("\n[yellow]Interrupted. Type 'exit' to quit or continue chatting.[/yellow]")

    except EOFError:
      aConsole.print("\n[yellow]Goodbye! 👋[/yellow]")
      break

    except Exception as e:
      aConsole.print(f"\n[bold red]Unexpected error:[/bold red] {e}")

    finally:
      aConsole.print("[dim]You can continue chatting or type 'exit' to quit[/dim]")
