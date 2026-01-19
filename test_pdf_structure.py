from pdfminer.high_level import extract_pages
from pdfminer.layout import LTTextContainer, LTChar, LTImage, LTFigure

pdf_path = "FAQ - Legislação do Mato Grosso (Parceria AFRAC).pdf"

page_count = 0
text_elements = 0
image_elements = 0

for page_layout in extract_pages(pdf_path):
    page_count += 1
    for element in page_layout:
        if isinstance(element, LTTextContainer):
            text_elements += 1
        elif isinstance(element, (LTImage, LTFigure)):
            image_elements += 1
    
    if page_count <= 2:  # Only check first 2 pages
        print(f"\nPage {page_count}:")
        print(f"  Elements: {len(list(page_layout))}")
        for i, element in enumerate(page_layout):
            print(f"  Element {i}: {type(element).__name__}")
            if isinstance(element, LTTextContainer):
                text = element.get_text()
                print(f"    Text length: {len(text)}, Preview: {text[:100]}")

print(f"\nTotal pages: {page_count}")
print(f"Total text elements: {text_elements}")
print(f"Total image elements: {image_elements}")
