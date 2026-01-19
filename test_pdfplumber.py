try:
    import pdfplumber
    
    with pdfplumber.open("FAQ - Legislação do Mato Grosso (Parceria AFRAC).pdf") as pdf:
        print(f"Number of pages: {len(pdf.pages)}")
        print(f"PDF metadata: {pdf.metadata}")
        
        if len(pdf.pages) > 0:
            first_page = pdf.pages[0]
            text = first_page.extract_text()
            print(f"First page text length: {len(text) if text else 0}")
            print(f"First page text preview: {text[:300] if text else 'EMPTY'}")
except ImportError:
    print("pdfplumber not installed")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
