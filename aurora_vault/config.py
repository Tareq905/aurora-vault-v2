import os
import requests
from rich.progress import Progress, BarColumn, TextColumn, TimeRemainingColumn
from rich.console import Console

console = Console()

# Dataset URL for the Aurora Vault index (hosted on Hugging Face)
INDEX_URL = "https://huggingface.co/datasets/tareq052/aurora-vault-index/resolve/main/index.pkl"


def get_paths(base_path=None):
    if base_path is None:
        base_path = os.getcwd()

    rag_dir = os.path.join(base_path, "rag")
    index_path = os.path.join(rag_dir, "index.pkl")

    return rag_dir, index_path


def ensure_dirs(path):
    os.makedirs(path, exist_ok=True)


def download_index(index_path):
    console.print("\n[bold cyan]Aurora Vault Setup[/bold cyan]")
    console.print("Initializing RAG system...\n")
    console.print("[yellow]Downloading core index. This may take a few minutes...[/yellow]\n")

    response = requests.get(INDEX_URL, stream=True)
    total = int(response.headers.get("content-length", 0))

    with open(index_path, "wb") as file, Progress(
        TextColumn("[bold blue]Downloading"),
        BarColumn(),
        TextColumn("{task.percentage:>3.0f}%"),
        TimeRemainingColumn(),
    ) as progress:

        task = progress.add_task("download", total=total)

        for chunk in response.iter_content(chunk_size=1024 * 1024):
            if chunk:
                file.write(chunk)
                progress.update(task, advance=len(chunk))

    console.print("\n[bold green]Download complete.[/bold green]\n")


def ensure_index_exists(base_path=None):
    rag_dir, index_path = get_paths(base_path)

    ensure_dirs(rag_dir)

    if not os.path.exists(index_path):
        download_index(index_path)

        console.print(
            f"[bold green]Aurora Vault ready.[/bold green]\n"
            f"RAG system initialized at: [cyan]{index_path}[/cyan]\n"
        )

    return index_path