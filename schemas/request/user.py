"""用户相关请求数据模型."""

from typing import Optional

from pydantic import BaseModel, EmailStr, Field, field_validator

from enums import UserRole


class UserCreateRequest(BaseModel):
    """创建用户请求模型."""

    username: str = Field(..., min_length=3, max_length=50, description="用户名")
    email: EmailStr = Field(..., description="邮箱地址")
    role: UserRole = Field(UserRole.USER, description="用户角色")

    @field_validator("username")
    @classmethod
    def username_alphanumeric(cls, v: str) -> str:
        """验证用户名为字母数字组合."""
        if not v.strip().isalnum():
            raise ValueError("用户名只能包含字母和数字")
        return v.strip()


class UserUpdateRequest(BaseModel):
    """更新用户请求模型."""

    email: Optional[EmailStr] = Field(None, description="邮箱地址")
    role: Optional[UserRole] = Field(None, description="用户角色")
