import PyPDF2

def extract_text_from_pdf(uploaded_file):
    """
    uploaded_file: a file-like object (Streamlit uploader returns this)
    returns: extracted text string
    """
    reader = PyPDF2.PdfReader(uploaded_file)
    text = ""
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"
    return text
