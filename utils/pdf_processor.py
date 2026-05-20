# utils/pdf_processor.py

import pdfplumber
from docx import Document

def extract_text_from_file(uploaded_file):
    """
    根据文件类型（PDF 或 DOCX），提取文件中的纯文本内容。
    """
    text = ""
    try:
        # 处理 PDF 文件
        if uploaded_file.name.lower().endswith('.pdf'):
            with pdfplumber.open(uploaded_file) as pdf:
                for page in pdf.pages:
                    # 提取每一页的文字
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"
                        
        # 处理 Word 文件
        elif uploaded_file.name.lower().endswith('.docx'):
            doc = Document(uploaded_file)
            for para in doc.paragraphs:
                text += para.text + "\n"
                
        else:
            return "不支持的文件格式，请上传 .pdf 或 .docx 文件。"
            
    except Exception as e:
        return f"文件解析时发生错误: {str(e)}"
        
    return text.strip()

