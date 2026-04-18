import tempfile
import os
import pymupdf4llm

def extract_text_from_pdf(file_bytes: bytes) -> str:
    """
    从 PDF 字节流中提取文本（Markdown 格式）
    """
    # 获取临时目录（从环境变量或默认）
    temp_dir = os.environ.get("TEMP_DIR", "/tmp/pdf_extractor")
    os.makedirs(temp_dir, exist_ok=True)

    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf", dir=temp_dir) as tmp:
        tmp.write(file_bytes)
        tmp_path = tmp.name

    try:
        # 使用高性能库提取文本
        md_text = pymupdf4llm.to_markdown(tmp_path)
        return md_text
    finally:
        # 确保临时文件被删除
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)