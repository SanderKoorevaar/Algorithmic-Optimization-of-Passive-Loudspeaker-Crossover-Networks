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


def show_results(measurement_data, frequency):
    console = Console()

    print(frequency)
    console.rule()

    for data in measurement_data:
        print(f"name: {data["name"]}")
        print("")
        print(f"impedance: {data["impedance"]}")
        print("")
        print(f"acoustic response: {data["acoustic_response"]}")
        print("")
        console.rule()
        print("")
