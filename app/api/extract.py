from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
import time
from app.config import get_settings
from app.services.pdf_extractor import extract_text_from_pdf

router = APIRouter()
settings = get_settings()

@router.post("/extract")
async def extract_pdf(file: UploadFile = File(...)):
    # 文件类型校验
    if not file.filename.lower().endswith('.pdf'):
        raise HTTPException(400, "仅支持 PDF 文件")

    # 读取内容并检查大小
    content = await file.read()
    size_mb = len(content) / (1024 * 1024)
    if size_mb > settings.MAX_FILE_SIZE_MB:
        raise HTTPException(413, f"文件过大，最大允许 {settings.MAX_FILE_SIZE_MB} MB")

    # 执行提取
    start = time.time()
    try:
        text = extract_text_from_pdf(content)
    except Exception as e:
        raise HTTPException(500, f"提取失败: {str(e)}")

    elapsed = time.time() - start
    return JSONResponse({
        "status": "success",
        "filename": file.filename,
        "pages": text.count("\f") + 1 if text else 0,
        "extraction_time_sec": round(elapsed, 2),
        "text": text
    })