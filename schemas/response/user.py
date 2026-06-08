"""用户相关响应数据模型."""

from datetime import datetime

from pydantic import BaseModel, Field

from enums import UserRole


class UserResponse(BaseModel):
    """用户详情响应模型."""

    id: int = Field(..., description="用户ID")
    username: str = Field(..., description="用户名")
    email: str = Field(..., description="邮箱地址")
    role: UserRole = Field(..., description="用户角色")
    created_at: datetime = Field(..., description="创建时间")


class UserListResponse(BaseModel):
    """用户列表响应模型."""

    total: int = Field(..., description="总数")
    page: int = Field(..., description="当前页码")
    page_size: int = Field(..., description="每页数量")
    items: list[UserResponse] = Field(..., description="用户列表")
