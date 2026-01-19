from markitdown import MarkItDown

md = MarkItDown()
result = md.convert("FAQ - Legislação do Mato Grosso (Parceria AFRAC).pdf")
print(f"Type of result: {type(result)}")
print(f"Result attributes: {dir(result)}")
print(f"Text content length: {len(result.text_content) if hasattr(result, 'text_content') else 'N/A'}")
print(f"Text content preview: {result.text_content[:200] if hasattr(result, 'text_content') and result.text_content else 'EMPTY OR NONE'}")
