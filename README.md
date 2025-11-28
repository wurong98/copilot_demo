# 访客统计网站 - 学习项目

一个前后端分离的访客统计网站,记录并展示每位访客的访问信息。

## 技术栈

- **前端**: React 18
- **后端**: Python Flask 3.0
- **数据库**: SQLite

## 功能特性

- 🎯 自动记录访客 IP 地址、访问时间
- 🌐 解析并展示浏览器和操作系统信息
- 📊 实时显示总访问人数
- 📋 访客列表展示(最近100条记录)
- 🔄 自动刷新数据(每30秒)
- 📱 响应式设计,支持移动端

## 项目结构

```
copilot/
├── backend/              # 后端服务
│   ├── app.py           # Flask 主程序
│   ├── requirements.txt # Python 依赖
│   ├── visitors.db      # SQLite 数据库(自动生成)
│   └── README.md        # 后端文档
├── frontend/            # 前端应用
│   ├── src/
│   │   ├── App.js      # 主组件
│   │   └── App.css     # 样式文件
│   ├── package.json    # 前端依赖
│   └── README.md       # 前端文档
└── README.md           # 项目总文档
```

## 快速开始

### 环境要求

- **Python**: 3.8 或更高版本
- **Node.js**: 16 或更高版本
- **npm**: 8 或更高版本

### 1. 安装后端依赖

```powershell
# 进入后端目录
cd backend

# 创建虚拟环境(推荐)
python -m venv venv

# 激活虚拟环境
.\venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt
```

### 2. 安装前端依赖

```powershell
# 进入前端目录
cd frontend

# 安装依赖
npm install
```

### 3. 启动后端服务

```powershell
# 在 backend 目录下
python app.py
```

后端服务将在 `http://localhost:5000` 启动。

### 4. 启动前端服务

```powershell
# 在 frontend 目录下(新开一个终端)
npm start
```

前端应用将在 `http://localhost:3000` 自动打开。

## 使用说明

1. **访问网站**: 打开浏览器访问 `http://localhost:3000`
2. **自动记录**: 页面加载时自动记录您的访问信息
3. **查看统计**: 页面会显示总访问人数和访客列表
4. **实时更新**: 数据每30秒自动刷新,也可点击"刷新数据"按钮手动刷新

## API 接口

### 后端 API 端点

| 端点 | 方法 | 说明 |
|------|------|------|
| `/api/visit` | POST | 记录访客信息 |
| `/api/stats` | GET | 获取统计数据和访客列表 |
| `/api/health` | GET | 健康检查 |

详细 API 文档请查看 `backend/README.md`。

## 数据存储

项目使用 SQLite 数据库,数据存储在 `backend/visitors.db` 文件中。

### 数据库表结构

**visitors 表**:
- `id`: 主键,自增
- `ip_address`: 访客 IP 地址
- `visit_time`: 访问时间
- `user_agent`: 原始 User-Agent 字符串
- `browser`: 浏览器信息(名称和版本)
- `os`: 操作系统信息

### 数据迁移

迁移数据非常简单,只需复制 `backend/visitors.db` 文件即可。

## 部署说明

### 开发环境

按照"快速开始"部分的步骤运行即可。

### 生产环境

**后端部署**:
1. 使用 Gunicorn 或 uWSGI 作为 WSGI 服务器
2. 配置 Nginx 反向代理
3. 建议使用 systemd 管理服务

**前端部署**:
1. 构建生产版本: `npm run build`
2. 将 `build/` 目录部署到静态服务器
3. 或使用 Nginx/Apache 托管静态文件

**注意事项**:
- 修改前端 `App.js` 中的 `API_BASE_URL` 为实际后端地址
- 配置 CORS 允许的域名
- 使用 HTTPS 协议
- 定期备份 `visitors.db` 数据库文件

## 故障排除

### 前端无法连接后端

**错误**: "无法连接到服务器,请确保后端服务已启动"

**解决方案**:
1. 确认后端服务是否正常运行(`http://localhost:5000/api/health`)
2. 检查防火墙是否拦截了 5000 端口
3. 确认 `App.js` 中的 `API_BASE_URL` 配置正确

### CORS 跨域错误

**错误**: "Access to fetch at 'http://localhost:5000/api/...' from origin 'http://localhost:3000' has been blocked by CORS policy"

**解决方案**:
- 确认后端已安装并启用 `flask-cors`
- 检查 `app.py` 中的 CORS 配置

### 数据库错误

**错误**: 数据库相关错误

**解决方案**:
1. 删除 `backend/visitors.db` 文件,重新启动后端(会自动创建新数据库)
2. 检查文件权限,确保有读写权限

## 学习要点

这个项目涵盖了以下知识点:

### 后端 (Python Flask)
- Flask 框架基础
- RESTful API 设计
- SQLite 数据库操作
- CORS 跨域处理
- HTTP 请求头解析

### 前端 (React)
- React Hooks (useState, useEffect)
- 异步数据获取 (Fetch API)
- 组件状态管理
- 条件渲染
- CSS 样式设计

### 前后端交互
- HTTP 请求与响应
- JSON 数据格式
- API 接口设计
- 错误处理机制

## 扩展建议

可以尝试添加以下功能来进一步学习:

1. **用户认证**: 添加登录功能,保护统计数据
2. **数据可视化**: 使用图表库(如 Chart.js)展示访问趋势
3. **访客去重**: 区分独立访客和总访问次数
4. **地理位置**: 通过 IP 获取访客地理位置
5. **实时通知**: 使用 WebSocket 实现实时访客通知
6. **导出功能**: 支持导出访客数据为 CSV/Excel
7. **分页功能**: 访客列表添加分页
8. **搜索过滤**: 按 IP、时间范围搜索访客记录

## 许可证

MIT License - 自由使用和学习

## 联系方式

如有问题或建议,欢迎提出 Issue。

---

**祝学习愉快! 🎉**
