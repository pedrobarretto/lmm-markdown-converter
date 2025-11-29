from markitdown import MarkItDown

def convert_file(file_path: str) -> str:
    """
    Convert a file to Markdown using MarkItDown.
    
    Args:
        file_path (str): The path to the file to convert.
        
    Returns:
        str: The converted Markdown content.
    """
    md = MarkItDown()
    result = md.convert(file_path)
    return result.text_content
