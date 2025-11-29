import typer
import os
from pathlib import Path
from typing import Optional
from llm_markdown.converter import convert_file

app = typer.Typer()

@app.command()
def main(
    file_path: str = typer.Argument(..., help="Path to the file to convert (e.g., PDF, DOCX)."),
    output_path: Optional[str] = typer.Option(None, "--output", "-o", help="Optional output file path. Defaults to same name with .md extension.")
):
    """
    Convert a file to Markdown.
    """
    input_path = Path(file_path)
    
    if not input_path.exists():
        typer.echo(f"Error: File '{file_path}' not found.", err=True)
        raise typer.Exit(code=1)
        
    try:
        typer.echo(f"Converting '{file_path}'...")
        markdown_content = convert_file(str(input_path))
        
        if output_path:
            out_path = Path(output_path)
        else:
            out_path = input_path.with_suffix(".md")
            
        out_path.write_text(markdown_content, encoding="utf-8")
        typer.echo(f"Successfully converted to '{out_path}'")
        
    except Exception as e:
        typer.echo(f"Error converting file: {e}", err=True)
        raise typer.Exit(code=1)

if __name__ == "__main__":
    app()
