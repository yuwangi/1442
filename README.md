# H5 文本处理工具 (H5 Text Processing App)

## 🛠 技术栈
- Frontend: Native HTML + Alpine.js (3.x) + Tailwind CSS (3.x)
- Backend: Python 3.11 + FastAPI + Uvicorn
- Containerization: Docker + Docker Compose

## 🚀 启动指南 (How to Run)
1. 确保 Docker Desktop 已启动。
2. 在根目录执行：`docker compose up --build`
3. 等待容器启动完成...
   - 后端容器 `longmao_backend` 会在端口 8000 启动。
   - 前端容器 `longmao_frontend` 会在端口 3000 (映射自 80) 启动。

## 🔗 服务地址 (Services)
- Frontend: http://localhost:3000
- Backend Swagger: http://localhost:8000/docs
- Backend API: http://localhost:8000/process_text

## 🧪 测试指南 (How to Test)

### 1. 自动化接口测试 (cURL)
使用以下命令验证后端接口是否正常工作：

**场景 1：正常输入**
```bash
curl -X POST http://localhost:8000/process_text \
-H "Content-Type: application/json" \
-d '{"user_input": "  Hello World  "}'
# 预期返回: {"status":"success","result":"处理完成：长度为 11 字符","message":"处理成功"}
```

**场景 2：空输入（错误测试）**
```bash
curl -X POST http://localhost:8000/process_text \
-H "Content-Type: application/json" \
-d '{"user_input": ""}'
# 预期返回: {"status":"fail","result":"","message":"请输入文本"}
```

### 2. 界面交互测试 (Browser)
1. 打开浏览器访问 [http://localhost:3000](http://localhost:3000)。
2. **UI 检查**：
   - 确认背景是否为渐变色。
   - 确认卡片是否具有毛玻璃效果。
3. **功能检查**：
   - 不输入内容直接点击“开始处理”，应出现红色提示“请输入有效文本内容”。
   - 输入文本（如 "123"）并点击提交，按钮应变为“AI 处理中...”并禁用。
   - 处理完成后，应弹出成功的模态框，点击“完成”后输入框自动清空。

## 📜 功能说明
- 输入文本后点击提交，后端会去除首尾空格并统计字符长度。
- 前端实现了输入判空提示、提交时 Loading 状态、成功后自动清空输入框等交互。

---

## 🐳 Docker 镜像说明
- **Backend**: 基于 `python:3.11-slim`，安装了 FastAPI, Uvicorn, Pydantic。
- **Frontend**: 基于 `nginx:alpine`，通过 Nginx 托管静态 HTML 文件。
- **构建加速**: 若构建缓慢，可在 Dockerfile 中配置 pip 镜像源。

