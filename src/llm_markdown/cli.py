import typer
import os
from pathlib import Path
from typing import Optional
from llm_markdown.converter import convert_file

app = typer.Typer()

@app.command()
def main(
    file_path: Optional[str] = typer.Argument(None, help="Path to the file to convert (e.g., PDF, DOCX)."),
    output_path: Optional[str] = typer.Option(None, "--output", "-o", help="Optional output file path. Defaults to same name with .md extension."),
    folder: Optional[str] = typer.Option(None, "--folder", help="Path to folder to convert.")
):
    """
    Convert a file or all files in a folder to Markdown.
    """
    if folder:
        folder_path = Path(folder)
        if not folder_path.exists() or not folder_path.is_dir():
            typer.echo(f"Error: Folder '{folder}' not found or is not a directory.", err=True)
            raise typer.Exit(code=1)

        # Create output directory
        output_dir_name = f"{folder_path.name}-markdown"
        output_dir = Path.cwd() / output_dir_name
        output_dir.mkdir(exist_ok=True)
        typer.echo(f"Created output directory: {output_dir}")

        # Iterate over files in the folder
        for file_item in folder_path.iterdir():
            if file_item.is_file() and not file_item.name.startswith('.'):
                try:
                    typer.echo(f"Converting '{file_item.name}'...")
                    markdown_content = convert_file(str(file_item))
                    
                    out_path = output_dir / file_item.with_suffix(".md").name
                    out_path.write_text(markdown_content, encoding="utf-8")
                    typer.echo(f"Successfully converted to '{out_path}'")
                except Exception as e:
                    typer.echo(f"Error converting file '{file_item.name}': {e}", err=True)
                    # Continue converting other files even if one fails

    elif file_path:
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
    else:
        typer.echo("Error: Please provide either a file path or use the --folder option.", err=True)
        raise typer.Exit(code=1)

if __name__ == "__main__":
    app()
