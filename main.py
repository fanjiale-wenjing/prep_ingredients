"""FastAPI 项目入口模块.

初始化 FastAPI 实例、全局配置、异常拦截器和路由注册.
"""

import logging
import sys

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from config.config import settings
from routers import (
    food_router,
    home_router,
    plan_router,
    recipe_router,
    user_food_router,
)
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
    """处理自定义业务异常."""
    logger.warning(f"App exception: {exc.message}, code={exc.code}")
    response = BaseResponse.error(code=exc.code, msg=exc.message)
    return JSONResponse(status_code=exc.code, content=response.model_dump())


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    """处理未捕获的全局异常."""
    logger.error(f"Unhandled exception: {exc}", exc_info=True)
    response = BaseResponse.error(code=500, msg="系统内部错误")
    return JSONResponse(status_code=500, content=response.model_dump())


@app.get("/health", summary="健康检查", description="服务健康状态检查接口")
async def health_check() -> BaseResponse[dict]:
    """健康检查接口."""
    return BaseResponse.success(
        data={"status": "healthy", "version": settings.APP_VERSION, "env": settings.ENV}
    )


# 注册路由
app.include_router(home_router, prefix="/api/v1")
app.include_router(recipe_router, prefix="/api/v1")
app.include_router(plan_router, prefix="/api/v1")
app.include_router(user_food_router, prefix="/api/v1")
app.include_router(food_router, prefix="/api/v1")


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG,
    )
