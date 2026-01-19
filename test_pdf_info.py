import PyPDF2

# Try to read the PDF with PyPDF2 to see if it's valid
with open("FAQ - Legislação do Mato Grosso (Parceria AFRAC).pdf", "rb") as f:
    reader = PyPDF2.PdfReader(f)
    print(f"Number of pages: {len(reader.pages)}")
    print(f"PDF metadata: {reader.metadata}")
    
    # Try to extract text from first page
    if len(reader.pages) > 0:
        first_page = reader.pages[0]
        text = first_page.extract_text()
        print(f"First page text length: {len(text)}")
        print(f"First page text preview: {text[:200] if text else 'EMPTY'}")
