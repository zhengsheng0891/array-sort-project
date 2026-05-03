# 前端开发说明

## 快速开始

### 1. 启动服务
```bash
python -m http.server 3000
```

### 2. 打开浏览器
访问 http://localhost:3000

## 项目结构

- `index.html` - 单页面应用入口

## 技术栈

- **Framework**: Vue.js 3 (CDN)
- **Styling**: CSS3 现代样式
- **API Client**: Fetch API

## 功能说明

### 排序功能

1. 用户在输入框输入以逗号分隔的数字
2. 点击排序按钮或按 Enter
3. 前端发送 POST 请求到 `/api/sort`
4. 后端返回排序结果
5. 前端展示原数组和排序后的数组

### 效果

- ✨ 输入验证 - 检查是否为有效数字
- 🔄 加载状态 - 排序时显示加载指示器
- ⚠️ 错误处理 - 显示友好的错误信息
- 📱 响应式设计 - 适配各种屏幕尺寸

## 代码结构

### HTML 部分
- 输入框接收数组
- 排序按钮触发排序
- 结果显示区域

### CSS 部分
- 现代渐变背景
- 响应式布局
- 动画效果

### Vue.js 部分
```javascript
data() {
  return {
    inputArray: '',      // 输入的数组
    result: null,        // 结果
    loading: false       // 加载状态
  }
}
```

方法：
- `sortArray()` - 调用排序 API

## 开发指南

### 修改 API 地址

编辑此处：
```javascript
const response = await fetch('http://localhost:8000/api/sort', {
```

### 添加输入验证

在 Vue 的 `methods` 中修改验证逻辑：
```javascript
if (arr.length > 10000) {
  // 自定义错误处理
}
```

### 自定义样式

所有样式都在 `<style>` 标签中，可直接修改。

### 添加新功能

#### 1. 添加二分查找功能

HTML:
```html
<div class="form-group">
  <input v-model="searchTarget" placeholder="输入要查找的数字" />
  <button @click="searchArray">查找</button>
</div>
```

JavaScript:
```javascript
async searchArray() {
  const response = await fetch('http://localhost:8000/api/search', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ 
      array: arr, 
      target: parseInt(this.searchTarget) 
    })
  });
  // 处理响应
}
```

## 样式自定义

### 颜色方案

```css
/* 主色调 */
#667eea  /* 蓝紫色 */
#764ba2  /* 深紫色 */

/* 成功色 */
#27ae60  /* 绿色 */

/* 错误色 */
#e74c3c  /* 红色 */
```

### 响应式设计

```css
/* 添加媒体查询支持平板和手机 */
@media (max-width: 600px) {
  .container {
    padding: 20px;
  }
}
```

## 性能优化

1. **减少重排**: 使用 CSS transform
2. **异步加载**: 前端脚本加载无阻塞
3. **缓存**: 浏览器自动缓存静态资源

## 浏览器兼容性

- Chrome 51+
- Firefox 54+
- Safari 10+
- Edge 15+

## 调试技巧

### 打开开发者工具
按 `F12` 或 `Cmd + Option + I` (Mac)

### 查看网络请求
1. Network 标签
2. 查看 `/api/sort` 请求
3. 查看 Request/Response

### 查看控制台错误
1. Console 标签
2. 查看任何 JavaScript 错误

## 常见问题

**Q: 输入框显示灰色？**
A: 说明排序正在进行中，请等待完成。

**Q: 样式不生效？**
A: 清除浏览器缓存 (Ctrl+Shift+Del) 并刷新。

**Q: 如何修改输入框占位符？**
A: 修改 HTML 中的 `placeholder` 属性：
```html
<input placeholder="自定义提示文字" />
```

## 构建和部署

### 生产构建

将 `index.html` 复制到 Web 服务器：

```bash
# 使用 Nginx
cp index.html /var/www/html/

# 使用 Apache
cp index.html /var/www/

# 使用云存储 (如 AWS S3)
aws s3 cp index.html s3://your-bucket/
```

### Docker 部署

```dockerfile
FROM python:3.10-slim
WORKDIR /app
COPY . .
CMD ["python", "-m", "http.server", "3000"]
```

## 优化建议

1. **使用 CDN 加速 Vue.js** - 选择离用户最近的 CDN 节点
2. **压缩 CSS/HTML** - 生产环境使用压缩工具
3. **添加 Service Worker** - 支持离线功能
4. **使用 HTTPS** - 确保数据安全传输
