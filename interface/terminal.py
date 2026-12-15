import rich
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt
from rich.align import Align

console = Console()

def start():
    # config_file = Prompt.ask("config.toml file path")
    # measurement_file = Prompt.ask("measurement.toml file path")

    console.print(Panel(Align.center("Algorithmic-Optimization-of-Passive-Loudspeaker-Crossover-Networks")))

def show_results(component_names, component_values):
    console.print("results")