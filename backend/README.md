# 后端服务 - 访客统计 API

基于 Flask 的访客统计后端服务,使用 SQLite 数据库存储访客信息。

## 功能特性

- 记录访客 IP 地址、访问时间、浏览器和操作系统信息
- 提供访客统计数据 API
- 支持跨域访问(CORS)
- 自动解析浏览器和操作系统信息

## API 接口

### 1. 记录访问
- **URL**: `/api/visit`
- **方法**: `POST`
- **描述**: 自动记录访客信息
- **返回**: `{ "success": true, "message": "访问记录成功" }`

### 2. 获取统计
- **URL**: `/api/stats`
- **方法**: `GET`
- **描述**: 获取总访问人数和最近100条访问记录
- **返回**: 
```json
{
  "success": true,
  "total_visits": 123,
  "visitors": [
    {
      "id": 1,
      "ip": "192.168.1.1",
      "time": "2025-11-28 10:30:45",
      "browser": "Chrome 120.0.0",
      "os": "Windows 10"
    }
  ]
}
```

### 3. 健康检查
- **URL**: `/api/health`
- **方法**: `GET`
- **描述**: 检查服务是否正常运行
- **返回**: `{ "status": "ok" }`

## 技术栈

- Flask 3.0.0 - Web 框架
- flask-cors 4.0.0 - 跨域支持
- user-agents 2.2.0 - User-Agent 解析
- SQLite - 数据库

## 数据库结构

### visitors 表
| 字段 | 类型 | 说明 |
|------|------|------|
| id | INTEGER | 主键,自增 |
| ip_address | TEXT | IP 地址 |
| visit_time | TEXT | 访问时间 |
| user_agent | TEXT | 原始 User-Agent |
| browser | TEXT | 浏览器信息 |
| os | TEXT | 操作系统信息 |
