# GeoAI Decision System - Backend (初始骨架)

这是项目后端的初始化骨架，包含 FastAPI 应用、数据库连接、服务层和示例测试。

快速开始

1. 创建虚拟环境并安装依赖：

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1; pip install -r requirements.txt
```

2. 运行开发服务器：

```powershell
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

3. 运行测试：

```powershell
pytest -q
```

项目结构说明见项目根目录说明（已按要求生成）。
