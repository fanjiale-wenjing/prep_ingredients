"""业务枚举模块，统一管理状态码、类型常量."""

from enum import Enum


class ResponseCode(Enum):
    """统一响应状态码枚举."""

    SUCCESS = 200
    PARAM_ERROR = 400
    UNAUTHORIZED = 401
    FORBIDDEN = 403
    NOT_FOUND = 404
    BUSINESS_ERROR = 422
    SYSTEM_ERROR = 500


class TaskStatus(Enum):
    """任务状态枚举."""

    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    FAILED = "failed"


class UserRole(Enum):
    """用户角色枚举."""

    ADMIN = "admin"
    USER = "user"
    GUEST = "guest"
