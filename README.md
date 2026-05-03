# 数组排序应用 (Array Sort Project)

一个简单但完整的前后端分离项目，提供数组排序功能。

## 🎯 项目特点

- ✨ **现代前端**: Vue.js 3 + 现代 CSS
- 🚀 **高效后端**: FastAPI 框架，自动生成 API 文档
- 🔄 **跨域支持**: CORS 完全配置
- 📝 **完整文档**: Swagger/OpenAPI 自动文档
- 🧪 **易于测试**: 前后端独立，易于开发和测试

## 📁 项目结构

```
array-sort-project/
├── backend/                 # 后端 Python Flask API
│   ├── app.py              # FastAPI 应用主文件
│   └── requirements.txt     # Python 依赖
├── frontend/               # 前端 Vue.js 应用
│   └── index.html         # 单页面应用
├── docker-compose.yml     # Docker 快速启动配置 (可选)
├── .gitignore             # Git 忽略文件
└── README.md              # 此文件
```

## 🚀 快速开始

### 前置要求

- Python 3.7+
- Node.js (可选，仅用于前端开发)

### 方式一：本地运行

#### 步骤 1: 安装后端依赖

```bash
cd array-sort-project/backend
pip install -r requirements.txt
```

#### 步骤 2: 启动后端服务

```bash
# 在 backend 目录下
python -m uvicorn app:app --reload --host 0.0.0.0 --port 8000
```

输出应该显示：
```
Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
Uvicorn running on http://0.0.0.0:8000
```

#### 步骤 3: 启动前端服务

在新的终端窗口运行：

```bash
cd array-sort-project/frontend
python -m http.server 3000
```

输出应该显示：
```
Serving HTTP on 0.0.0.0 port 3000 (http://0.0.0.0:3000/) ...
```

#### 步骤 4: 打开应用

在浏览器中访问：**http://localhost:3000**

---

### 方式二：使用 Docker Compose (推荐)

```bash
cd array-sort-project
docker-compose up -d
```

然后访问：**http://localhost:3000**

停止服务：
```bash
docker-compose down
```

---

## 📖 使用说明

1. **输入数组**: 在输入框中输入以逗号分隔的数字
   - 示例: `64, 34, 25, 12, 22`

2. **执行排序**: 
   - 点击 **✨ 排序** 按钮 
   - 或按 **Enter** 键

3. **查看结果**: 原数组和排序后的数组会在下方显示

---

## 🔌 API 文档

### 完整 API 文档

启动后端服务后，访问：

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### API 端点

#### 1. 健康检查
```
GET /
```

**响应示例**:
```json
{
  "message": "Array Sorting API is running",
  "docs": "访问 /docs 查看完整 API 文档"
}
```

#### 2. 排序数组
```
POST /api/sort
```

**请求体**:
```json
{
  "array": [64, 34, 25, 12, 22]
}
```

**响应**:
```json
{
  "sorted": [12, 22, 25, 34, 64],
  "status": "success",
  "size": 5
}
```

#### 3. 查找元素 (可选)
```
POST /api/search
```

**请求体**:
```json
{
  "array": [64, 34, 25, 12, 22],
  "target": 25
}
```

**响应**:
```json
{
  "target": 25,
  "index": 2,
  "found": true,
  "status": "success"
}
```

---

## 🛠️ 开发指南

### 后端开发

#### 修改 API 逻辑

编辑 `backend/app.py`：

```python
@app.post("/api/sort")
def sort_array(request: SortRequest):
    """自定义排序逻辑"""
    arr = request.array.copy()
    # 修改排序算法
    bubble_sort(arr)
    return {"sorted": arr, "status": "success"}
```

#### 添加新端点

```python
@app.post("/api/new-endpoint")
def new_endpoint(data: YourModel):
    """新端点"""
    return {"result": "success"}
```

#### 重新加载依赖

```bash
cd backend
pip install -r requirements.txt
```

### 前端开发

编辑 `frontend/index.html` 中的 Vue.js 代码或 HTML/CSS。

修改 API 端点地址：
```javascript
const response = await fetch('http://localhost:8000/api/sort', {
    // ...
});
```

---

## 🐛 故障排除

### 问题 1: 前端无法连接到后端
**症状**: 点击排序时显示"连接失败"

**解决方案**:
1. 确认后端服务在运行: http://localhost:8000
2. 检查浏览器控制台 (F12) 的错误信息
3. 确保没有防火墙阻止
4. 清除浏览器缓存并刷新页面

```bash
# 重新启动后端
cd backend
python -m uvicorn app:app --reload --host 0.0.0.0 --port 8000
```

### 问题 2: 模块未找到错误
**症状**: `ModuleNotFoundError: No module named 'fastapi'`

**解决方案**:
```bash
cd backend
pip install -r requirements.txt
```

### 问题 3: 端口已被占用

**更改后端端口**:
```bash
python -m uvicorn app:app --port 8001
```
然后修改前端 `index.html` 中的端口：
```javascript
fetch('http://localhost:8001/api/sort', {})
```

**更改前端端口**:
```bash
cd frontend
python -m http.server 3001
```

### 问题 4: CORS 错误
**症状**: 浏览器控制台显示 CORS 错误

**解决方案**: 已在 `app.py` 中配置了完整的 CORS 支持，如果仍有问题：
```python
# 在 app.py 中修改 CORS 配置
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # 指定前端地址
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

---

## 📦 依赖

### 后端依赖
- `fastapi`: 现代 Python Web 框架
- `uvicorn`: ASGI Web 服务器
- `pydantic`: 数据验证库

### 前端依赖
- `Vue.js 3`: 通过 CDN 引入，无需本地安装

---

## 🔒 安全性

当部署到生产环境时：

1. **禁用自动重加载**:
```bash
python -m uvicorn app:app --host 0.0.0.0 --port 8000
```

2. **限制 CORS 来源**:
```python
allow_origins=["https://yourdomain.com"]
```

3. **添加身份验证**:
```python
from fastapi.security import HTTPBearer
security = HTTPBearer()
```

4. **使用 HTTPS**:
```bash
# 生产环境使用 HTTPS
uvicorn app:app --ssl-keyfile=key.pem --ssl-certfile=cert.pem
```

---

## 📝 日志和调试

### 启用详细日志

```bash
# 增加日志级别
python -m uvicorn app:app --log-level debug
```

### 浏览器调试

1. 按 **F12** 打开开发者工具
2. 切换到 **Network** 标签查看 API 请求
3. 切换到 **Console** 标签查看 JavaScript 错误

---

## 📚 进阶功能

### 添加数据库支持

```bash
pip install sqlalchemy psycopg2-binary
```

### 添加身份验证

```bash
pip install python-jose passlib
```

### 部署到云平台

- **Heroku**: `git push heroku main`
- **AWS**: 使用 Elastic Beanstalk
- **阿里云**: 使用 ECS + RDS

---

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

---

## 📄 许可证

MIT License

---

## 👨‍💻 作者

由 AI 助手创建

---

## 📞 支持

如有问题，请：
1. 检查 API 文档: http://localhost:8000/docs
2. 查看浏览器控制台错误
3. 查看后端日志输出

祝你使用愉快！ 🎉
