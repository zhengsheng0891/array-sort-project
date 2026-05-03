# 后端开发说明

## 快速开始

### 1. 安装依赖
```bash
pip install -r requirements.txt
```

### 2. 启动服务
```bash
python -m uvicorn app:app --reload --host 0.0.0.0 --port 8000
```

### 3. 查看 API 文档
访问 http://localhost:8000/docs

## 项目结构

- `app.py` - FastAPI 主应用
- `requirements.txt` - Python 依赖

## 核心功能

### bubble_sort(arr)
冒泡排序算法，对数组进行原地排序。

### binary_search(arr, target)
二分查找算法，在已排序的数组中查找元素。

## API 端点

### POST /api/sort
排序数组

**请求**:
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

### POST /api/search
查找元素

**请求**:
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

## 开发指南

### 添加新的 API 端点

```python
@app.post("/api/new-feature")
def new_feature(request: YourModel):
    """功能描述"""
    # 实现逻辑
    return {"result": "success"}
```

### 修改排序算法

编辑 `bubble_sort()` 函数，或添加新的排序算法。

### 错误处理

所有端点都应该处理异常并返回有意义的错误信息：

```python
try:
    # 逻辑
    return {"status": "success"}
except Exception as e:
    return {"error": str(e), "status": "error"}
```

## 生产部署

使用生产级 ASGI 服务器：

```bash
pip install gunicorn
gunicorn -w 4 -k uvicorn.workers.UvicornWorker app:app
```

或使用 Gunicorn + Uvicorn：

```bash
uvicorn app:app --workers 4 --host 0.0.0.0 --port 8000
```

## 测试

使用 curl 测试 API：

```bash
# 排序测试
curl -X POST "http://localhost:8000/api/sort" \
  -H "Content-Type: application/json" \
  -d '{"array": [64, 34, 25, 12, 22]}'

# 查找测试
curl -X POST "http://localhost:8000/api/search" \
  -H "Content-Type: application/json" \
  -d '{"array": [64, 34, 25, 12, 22], "target": 25}'
```

## 常见问题

**Q: 如何修改监听端口？**
A: 修改启动命令中的 `--port` 参数：
```bash
python -m uvicorn app:app --port 8001
```

**Q: 如何启用自动重加载？**
A: 使用 `--reload` 标志：
```bash
python -m uvicorn app:app --reload
```

**Q: 如何禁用 CORS？**
A: 在 `app.py` 中移除 CORS 中间件。
