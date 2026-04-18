FROM python:3.11-slim AS builder

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir --user -r requirements.txt

FROM python:3.11-slim
WORKDIR /app

# 从 builder 复制依赖
COPY --from=builder /root/.local /root/.local
COPY ./app /app/app
COPY ./scripts /app/scripts

# 创建临时文件目录
RUN mkdir -p /tmp/pdf_extractor && chmod 777 /tmp/pdf_extractor

ENV PATH=/root/.local/bin:$PATH \
    PYTHONPATH=/app

# 健康检查
HEALTHCHECK --interval=30s --timeout=5s --start-period=5s --retries=3 \
    CMD python /app/scripts/healthcheck.py

# 使用 Gunicorn 管理 Uvicorn workers
CMD ["gunicorn", "app.main:app", "-k", "uvicorn.workers.UvicornWorker", "--workers", "4", "--bind", "0.0.0.0:8000", "--timeout", "60"]