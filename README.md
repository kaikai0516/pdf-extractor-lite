# PDF Extractor Lite

轻量级 PDF 文本提取 API，基于 **FastAPI** + **PyMuPDF**，无外部依赖（不需要 Redis、数据库等），支持 Docker 一键部署。提取速度快，输出 Markdown 格式文本，适合 RAG、文档索引等场景。

## ✨ 特性

- 🚀 **极速提取**：基于 PyMuPDF（fitz），性能领先
- 📦 **轻量部署**：单一 Docker 镜像，无额外中间件
- 📄 **Markdown 输出**：保留标题、段落结构，可直接用于 LLM 上下文
- 🔧 **简单配置**：通过环境变量调整文件大小、并发数等
- 🩺 **健康检查**：内置 `/health` 和 `/ready` 端点，便于容器编排
- 🛡️ **安全限制**：限制上传文件大小，防止恶意请求

## 🚀 快速开始

### 使用 Docker（推荐）

```bash
# 克隆仓库
git clone https://github.com/yourname/pdf-extractor-lite.git
cd pdf-extractor-lite

# 启动服务
docker-compose up -d
服务将在 http://localhost:8000 运行。

本地运行（开发调试）
bash
# 安装依赖
pip install -r requirements.txt

# 启动服务（自动重载）
uvicorn app.main:app --reload --port 8000
📖 API 使用说明
端点
POST /api/v1/extract

请求
Content-Type: multipart/form-data

参数: file (PDF 文件，最大 20MB，可配置)

响应
成功时返回 JSON：

json
{
  "status": "success",
  "filename": "document.pdf",
  "pages": 15,
  "extraction_time_sec": 0.42,
  "text": "# 一级标题\n\n正文内容...\n\n## 二级标题\n\n..."
}
pages: 估算的页数（基于换页符 \f 计数）

text: Markdown 格式的提取文本

错误响应
json
{
  "detail": "文件过大，最大允许 20 MB"
}
调用示例
cURL
bash
curl -X POST http://localhost:8000/api/v1/extract \
  -F "file=@/path/to/your.pdf" \
  --output result.json
Python
python
import requests

url = "http://localhost:8000/api/v1/extract"
files = {"file": open("example.pdf", "rb")}
resp = requests.post(url, files=files)
print(resp.json()["text"])
JavaScript (Node.js)
javascript
const FormData = require('form-data');
const fs = require('fs');
const axios = require('axios');

const form = new FormData();
form.append('file', fs.createReadStream('example.pdf'));

axios.post('http://localhost:8000/api/v1/extract', form, {
    headers: form.getHeaders()
}).then(res => console.log(res.data.text));
⚙️ 配置
通过环境变量配置（Docker 或 docker-compose.yml 中设置）：

变量名	默认值	说明
MAX_FILE_SIZE_MB	20	允许上传的最大 PDF 大小（MB）
DEBUG	false	是否开启调试模式（启用 /docs）
TEMP_DIR	/tmp/pdf_extractor	临时文件存放目录
WEB_CONCURRENCY	4	Gunicorn worker 数量（影响并发）
TIMEOUT	60	单个请求超时时间（秒）
调整并发数
编辑 docker-compose.yml 中的环境变量或 Docker run 命令：

bash
docker run -d -p 8000:8000 -e WEB_CONCURRENCY=8 pdf-extractor-lite
建议 WEB_CONCURRENCY = CPU 核心数 × 2。

🐳 生产部署建议
反向代理：使用 Nginx 或 Caddy 增加 HTTPS、限流、负载均衡。

资源限制：通过 Docker 限制 CPU 和内存（参考 docker-compose.yml 中的 deploy.resources）。

临时目录：可挂载为 tmpfs 提高 IO 性能：--tmpfs /tmp/pdf_extractor:size=512M。

监控：使用 Prometheus + Grafana 采集 /metrics（需自行添加 prometheus-client）。

水平扩展：启动多个容器，前置负载均衡器（如 Nginx）分发请求。

🧪 健康检查
GET /health：返回 {"status": "ok"}，用于存活探针（liveness probe）。

GET /ready：检查核心依赖是否可用，用于就绪探针（readiness probe）。

Docker 镜像已内置健康检查，可通过 docker ps 查看容器状态。

❓ 常见问题
1. 提取的中文是乱码怎么办？
原因：PDF 中未内嵌中文字体，或为扫描件（图片）。

解决方案：

对于文字版 PDF，确保原始文档包含字体子集。

对于扫描件，需要使用 OCR。本项目暂不支持 OCR，你可以集成 pymupdf 的 Tesseract 接口或使用其他 OCR 服务。

2. 如何处理大文件（>20MB）？
增大 MAX_FILE_SIZE_MB 环境变量，但会延长响应时间（可能超过 60 秒）。

建议切换为异步架构（引入 Celery + Redis），参考项目完整企业版。

3. 并发请求时响应变慢怎么办？
增加 WEB_CONCURRENCY（worker 数）。

确保 CPU 资源充足（每个 worker 约占用 0.5~1 核）。

若仍不足，水平扩展多个容器实例。

4. 临时文件未自动删除？
正常情况下代码会立即删除临时文件。若程序异常退出可能残留，可添加定时任务清理 /tmp/pdf_extractor 中超过 1 小时的文件。

5. 如何获取更详细的日志？
设置 DEBUG=true 环境变量，日志级别将变为 DEBUG，输出更多信息。

📄 开源协议
MIT © [Your Name]

🤝 贡献
欢迎提交 Issue 和 Pull Request。

