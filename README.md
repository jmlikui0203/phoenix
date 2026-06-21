# 鞋厂品质管理系统

Python + Vue 的鞋厂品质管理系统基础框架。

## 技术栈

- 后端：FastAPI
- 前端：Vue 3 + Vite
- 通信：前端通过 `/api` 代理访问后端 `http://127.0.0.1:8001`

## 目录结构

```text
backend/
  app/
    api/        API 路由
    core/       配置与核心服务
    schemas/    请求和响应模型
frontend/
  src/
    api/        前端 API 调用
    App.vue     品质管理工作台首页
```

## 启动后端

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8001
```

后端接口文档： http://localhost:8001/docs

## 启动前端

```powershell
cd frontend
npm.cmd install
npm.cmd run dev
```

前端地址： http://localhost:5173

如果你的 PowerShell 可以直接执行 `npm`，也可以把上面的 `npm.cmd` 写成 `npm`。

## 已包含的示例功能

- `GET /api/v1/health` 健康检查
- `GET /api/v1/inspections` 查询检验记录
- `POST /api/v1/inspections` 新增检验记录
- 前端品质看板基础页面

## 后续建议模块

- 用户、角色、权限
- 订单和款号主数据
- IQC、PQC、FQC、OQC 检验流程
- 缺陷分类和责任部门
- 返工追踪和改善措施
- 品质报表与趋势分析
