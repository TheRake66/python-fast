from libraries.catchable import Catchable
from platform import system
from subprocess import run
from shutil import which
from pathlib import Path
from enum import Enum

class SystemInvalidCmd(Catchable): message="Invalid command {} to run!"
class TerminalNotFound(Catchable): message="No terminal found!"
class UnknownSystem(Catchable): message="No instruction for this system!"

class OSName(Enum):
  Windows: int = 0
  Linux: int = 1
  MacOS: int = 2
  Unknown: int = -1

root: Path = Path(__file__).parent.parent
working: Path = Path.cwd()

match system():
  case "Windows": name: OSName = OSName.Windows
  case "Darwin": name: OSName = OSName.MacOS
  case "Linux": name: OSName = OSName.Linux
  case _: name: OSName = OSName.Unknown

def new_terminal(cmd: str) -> None:
  if name == OSName.Unknown: raise UnknownSystem()
  useshell: bool = name == OSName.Windows
  args: dict[OSName, list[str]] = {
    OSName.Windows: ["start", "cmd", "/c", cmd],
    OSName.MacOS: ["osascript", "-e", f'tell application "Terminal" to do script "{cmd}"'],
    OSName.Linux: [linux_terminal(), "--new-window", "--", "bash", "-i", "-c", f"{cmd}; exec bash"] }
  try: run(args[name], shell=useshell, check=True)
  except: raise SystemInvalidCmd(cmd)

def linux_terminal() -> str:
  alls: list[str] = [
    "ptyxis", "konsole", "gnome-terminal",
    "xfce4-terminal", "tilix", "alacritty",
    "kitty", "xterm" ]
  for one in alls:
    if which(one): return one
  raise TerminalNotFound()
