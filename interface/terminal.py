import rich
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt

console = Console()

def start():
    config_file = Prompt.ask("Config file path")
