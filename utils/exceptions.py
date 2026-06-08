"""自定义异常模块，定义业务异常体系."""


class BaseAppException(Exception):
    """应用基础异常类."""

    def __init__(self, message: str, code: int = 500) -> None:
        """初始化异常.

        Args:
            message: 异常消息
            code: 异常状态码
        """
        super().__init__(message)
        self.message = message
        self.code = code


class ParamException(BaseAppException):
    """参数异常（400）."""

    def __init__(self, message: str = "参数错误") -> None:
        """初始化参数异常.

        Args:
            message: 异常消息
        """
        super().__init__(message, code=400)


class UnauthorizedException(BaseAppException):
    """未授权异常（401）."""

    def __init__(self, message: str = "未授权") -> None:
        """初始化未授权异常.

        Args:
            message: 异常消息
        """
        super().__init__(message, code=401)


class ForbiddenException(BaseAppException):
    """禁止访问异常（403）."""

    def __init__(self, message: str = "禁止访问") -> None:
        """初始化禁止访问异常.

        Args:
            message: 异常消息
        """
        super().__init__(message, code=403)


class NotFoundException(BaseAppException):
    """资源不存在异常（404）."""

    def __init__(self, message: str = "资源不存在") -> None:
        """初始化资源不存在异常.

        Args:
            message: 异常消息
        """
        super().__init__(message, code=404)


class BusinessException(BaseAppException):
    """业务异常（422）."""

    def __init__(self, message: str = "业务处理失败") -> None:
        """初始化业务异常.

        Args:
            message: 异常消息
        """
        super().__init__(message, code=422)


class SystemException(BaseAppException):
    """系统异常（500）."""

    def __init__(self, message: str = "系统内部错误") -> None:
        """初始化系统异常.

        Args:
            message: 异常消息
        """
        super().__init__(message, code=500)
