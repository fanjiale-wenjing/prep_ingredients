"""FastAPI 项目入口模块.

初始化 FastAPI 实例、全局配置、异常拦截器和路由注册.
"""

import logging
import sys

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from config.config import settings
from routers import task_router, user_router
from schemas.response.base import BaseResponse
from utils.exceptions import BaseAppException

# 配置日志
logging.basicConfig(
    level=getattr(logging, settings.LOG_LEVEL.upper(), logging.INFO),
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    handlers=[logging.StreamHandler(sys.stdout)],
)
logger = logging.getLogger(__name__)

# 创建 FastAPI 实例
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    debug=settings.DEBUG,
    docs_url="/docs" if settings.DEBUG else None,
    redoc_url="/redoc" if settings.DEBUG else None,
)

# 注册 CORS 中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# 全局异常拦截器
@app.exception_handler(BaseAppException)
async def app_exception_handler(request: Request, exc: BaseAppException) -> JSONResponse:
    """处理自定义业务异常.

    Args:
        request: HTTP 请求对象
        exc: 自定义异常实例

    Returns:
        JSONResponse: 统一格式的错误响应
    """
    logger.warning(f"App exception: {exc.message}, code={exc.code}")
    response = BaseResponse.error(code=exc.code, msg=exc.message)
    return JSONResponse(status_code=exc.code, content=response.model_dump())


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    """处理未捕获的全局异常.

    Args:
        request: HTTP 请求对象
        exc: 异常实例

    Returns:
        JSONResponse: 统一格式的系统错误响应
    """
    logger.error(f"Unhandled exception: {exc}", exc_info=True)
    response = BaseResponse.error(code=500, msg="系统内部错误")
    return JSONResponse(status_code=500, content=response.model_dump())


# 注册路由
app.include_router(task_router, prefix="/api/v1")
app.include_router(user_router, prefix="/api/v1")


@app.get("/health", summary="健康检查", description="服务健康状态检查接口")
async def health_check() -> BaseResponse[dict]:
    """健康检查接口.

    Returns:
        BaseResponse: 包含服务状态信息
    """
    return BaseResponse.success(
        data={"status": "healthy", "version": settings.APP_VERSION, "env": settings.ENV}
    )


@app.get("/", summary="根路径", description="服务根路径")
async def root() -> BaseResponse[dict]:
    """根路径接口.

    Returns:
        BaseResponse: 包含服务基本信息
    """
    return BaseResponse.success(
        data={
            "app_name": settings.APP_NAME,
            "version": settings.APP_VERSION,
            "docs": "/docs",
        }
    )


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host=settings.HOST,
        port=9000,
        reload=settings.DEBUG,
    )
