from markitdown import MarkItDown

md = MarkItDown()
result = md.convert("FAQ - Legislação do Mato Grosso (Parceria AFRAC).pdf")
print(f"Title: {result.title}")
print(f"Markdown attribute: {result.markdown[:200] if result.markdown else 'EMPTY OR NONE'}")
print(f"Markdown length: {len(result.markdown) if result.markdown else 0}")
