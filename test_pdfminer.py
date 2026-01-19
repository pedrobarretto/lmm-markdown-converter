from pdfminer.high_level import extract_text

text = extract_text("FAQ - Legislação do Mato Grosso (Parceria AFRAC).pdf")
print(f"Text length: {len(text)}")
print(f"Text preview (first 500 chars):\n{text[:500]}")
