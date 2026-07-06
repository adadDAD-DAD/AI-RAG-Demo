from pypdf import PdfReader


def read_txt_file(uploaded_file):
    """
    读取 TXT 文件
    """
    content = uploaded_file.read()

    try:
        return content.decode("utf-8")
    except UnicodeDecodeError:
        return content.decode("gbk", errors="ignore")


def read_pdf_file(uploaded_file):
    """
    读取 PDF 文件
    """
    reader = PdfReader(uploaded_file)
    text = ""

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"

    return text


def read_uploaded_file(uploaded_file):
    """
    根据文件类型读取上传文件
    支持 TXT 和 PDF
    """
    if uploaded_file is None:
        return ""

    file_name = uploaded_file.name.lower()

    if file_name.endswith(".txt"):
        return read_txt_file(uploaded_file)

    if file_name.endswith(".pdf"):
        return read_pdf_file(uploaded_file)

    return ""
