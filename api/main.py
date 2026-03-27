"""
地铁站点业务数据洞察平台 - FastAPI 应用入口
"""

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
import os

from .database import engine, Base
from .routers import stations, products, passengers, sales, analysis

# 创建数据库表
Base.metadata.create_all(bind=engine)

# 创建 FastAPI 应用
app = FastAPI(
    title="合肥地铁站点业务数据洞察平台",
    description="实时展示合肥市区各个地铁站点的客流分析和销售数据",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# 配置 CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册 API 路由
app.include_router(stations.router, prefix="/api/v1", tags=["站点管理"])
app.include_router(products.router, prefix="/api/v1", tags=["商品管理"])
app.include_router(passengers.router, prefix="/api/v1", tags=["客流分析"])
app.include_router(sales.router, prefix="/api/v1", tags=["销售分析"])
app.include_router(analysis.router, prefix="/api/v1", tags=["综合分析"])

# 获取项目根目录
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


@app.get("/", response_class=HTMLResponse)
async def root():
    """根路径重定向到前端页面"""
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>合肥地铁站点业务数据洞察平台</title>
        <meta http-equiv="refresh" content="0;url=/index.html">
    </head>
    <body>
        <p>正在跳转到 <a href="/index.html">数据洞察平台</a>...</p>
    </body>
    </html>
    """


@app.get("/health")
async def health_check():
    """健康检查接口"""
    return {
        "status": "healthy",
        "message": "服务运行正常",
        "version": "1.0.0"
    }


# 挂载静态文件（前端页面）
if os.path.exists(os.path.join(BASE_DIR, "index.html")):
    app.mount("/", StaticFiles(directory=BASE_DIR, html=True), name="static")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
