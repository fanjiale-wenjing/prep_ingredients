"""项目配置模块，支持多环境配置加载."""

import os
from functools import lru_cache
from typing import Optional

from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """应用配置类，支持从环境变量和.env文件加载."""

    # 应用基础配置
    APP_NAME: str = Field("FastAPI Demo", description="应用名称")
    APP_VERSION: str = Field("1.0.0", description="应用版本号")
    ENV: str = Field("dev", description="运行环境标识")

    # 服务器配置
    HOST: str = Field("0.0.0.0", description="服务器监听地址")
    PORT: int = Field(8000, description="服务器监听端口")

    # 安全配置
    SECRET_KEY: str = Field("change-me-in-production", description="应用密钥")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(30, description="访问令牌过期时间（分钟）")

    # 跨域配置
    CORS_ORIGINS: list[str] = Field(["*"], description="允许的跨域来源列表")

    class Config:
        env_file_encoding = "utf-8"
        case_sensitive = False  # 即使 .env 里写的是小写 app_name ，也能正确映射到大写的 APP_NAME 字段上。


class DevSettings(Settings):
    """开发环境配置."""

    DEBUG: bool = Field(True, description="是否开启调试模式")
    LOG_LEVEL: str = Field("DEBUG", description="日志级别")

    class Config:
        env_file = "config/config.dev.env"


class TestSettings(Settings):
    """测试环境配置."""

    DEBUG: bool = Field(True, description="是否开启调试模式")
    LOG_LEVEL: str = Field("DEBUG", description="日志级别")

    class Config:
        env_file = "config/config.test.env"


class ProdSettings(Settings):
    """生产环境配置."""

    DEBUG: bool = Field(False, description="是否开启调试模式")
    LOG_LEVEL: str = Field("WARNING", description="日志级别")

    class Config:
        env_file = "config/config.prod.env"


# 环境映射表
_ENV_MAP = {
    "dev": DevSettings,
    "test": TestSettings,
    "prod": ProdSettings,
}


@lru_cache
def get_settings() -> Settings:
    """获取当前环境配置（单例缓存）.

    Returns:
        Settings: 当前环境配置实例
    """
    env = os.getenv("APP_ENV", "dev").lower()
    settings_cls = _ENV_MAP.get(env, DevSettings)
    return settings_cls()


# 全局配置实例
settings = get_settings()
