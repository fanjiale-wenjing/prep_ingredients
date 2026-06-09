"""响应码枚举."""

from enum import Enum


class ResponseCode(Enum):
    """响应码枚举."""

    SUCCESS = 200
    PARAM_ERROR = 400
    UNAUTHORIZED = 401
    FORBIDDEN = 403
    NOT_FOUND = 404
    BUSINESS_ERROR = 422
    SYSTEM_ERROR = 500
