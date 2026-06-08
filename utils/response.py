"""响应工具模块，提供统一响应构造方法."""

from typing import Any

from schemas.response.base import BaseResponse


def success_response(data: Any = None, msg: str = "success") -> BaseResponse[Any]:
    """构造成功响应.

    Args:
        data: 响应数据
        msg: 响应消息

    Returns:
        BaseResponse: 成功响应
    """
    return BaseResponse.success(data=data, msg=msg)


def error_response(code: int, msg: str) -> BaseResponse[Any]:
    """构造错误响应.

    Args:
        code: 错误码
        msg: 错误消息

    Returns:
        BaseResponse: 错误响应
    """
    return BaseResponse.error(code=code, msg=msg)
