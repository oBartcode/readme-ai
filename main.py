import typer
from rich.console import Console
from rich.spinner import Spinner
from rich.live import Live
from pathlib import Path
from dotenv import load_dotenv
from src.scanner import scan_project
from src.generator import generate_readme

load_dotenv()

app = typer.Typer()
console = Console()

@app.command()
def generate(
    path: str = typer.Argument(".", help="Caminho do projeto"),
    output: str = typer.Option("README.md", help="Nome do arquivo de saída")
):
    """Gera um README profissional para o seu projeto usando IA."""
    
    console.print(f"\n[bold cyan]📁 Analisando projeto em:[/] {path}\n")

    with Live(Spinner("dots", text="Escaneando arquivos..."), console=console):
        data = scan_project(path)

    console.print(f"[green]✓[/] {len(data['structure'])} arquivos encontrados")
    console.print(f"[green]✓[/] Linguagens: {', '.join(data['languages']) or 'N/A'}\n")

    with Live(Spinner("dots", text="Gerando README com IA..."), console=console):
        project_name = Path(path).resolve().name
        readme = generate_readme(data, project_name)

    output_path = Path(path) / output
    output_path.write_text(readme, encoding="utf-8")

    console.print(f"[bold green]✅ README gerado com sucesso:[/] {output_path}\n")

if __name__ == "__main__":
    app()