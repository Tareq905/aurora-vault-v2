from rich.console import Console
from rich.panel import Panel

console = Console()


def print_signature():
    console.print("[dim]◌ Aurora-Vault | RAG Engine Initialized[/dim]")


def show_building():
    console.print(Panel("[bold cyan]Building RAG index...[/bold cyan]", expand=False))


def show_ready():
    console.print(Panel("[bold green]RAG system ready.[/bold green]", expand=False))