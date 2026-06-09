"""基础响应数据模型."""

from typing import Any, Generic, Optional, TypeVar

from pydantic import BaseModel

T = TypeVar("T")


class BaseResponse(BaseModel, Generic[T]):
    """统一响应结构."""

    code: int = 200
    msg: str = "success"
    data: Optional[T] = None

    @classmethod
    def success(cls, data: Optional[T] = None, msg: str = "success") -> "BaseResponse[T]":
        """构造成功响应."""
        return cls(code=200, msg=msg, data=data)

    @classmethod
    def error(cls, code: int, msg: str) -> "BaseResponse[Any]":
        """构造错误响应."""
        return cls(code=code, msg=msg, data=None)


class PageData(BaseModel, Generic[T]):
    """分页数据结构."""

    total: int = 0
    page: int = 1
    page_size: int = 10
    items: list[T] = []
