# LLM Markdown Converter

A simple CLI tool to convert PDFs and other documents to Markdown using [MarkItDown](https://github.com/microsoft/markitdown).

## Installation

```bash
pip install .
```

## Usage

```bash
llm-convert path/to/document.pdf
```

This will create `path/to/document.md`.

You can also specify an output file:

```bash
llm-convert path/to/document.pdf -o output.md
```
