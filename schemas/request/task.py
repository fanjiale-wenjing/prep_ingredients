"""任务相关请求数据模型."""

from typing import Optional

from pydantic import BaseModel, Field, field_validator

from enums import TaskStatus


class TaskCreateRequest(BaseModel):
    """创建任务请求模型."""

    title: str = Field(..., min_length=1, max_length=100, description="任务标题")
    description: Optional[str] = Field(None, max_length=500, description="任务描述")

    @field_validator("title")
    @classmethod
    def title_not_empty(cls, v: str) -> str:
        """验证标题不为空."""
        if not v.strip():
            raise ValueError("任务标题不能为空")
        return v.strip()


class TaskUpdateRequest(BaseModel):
    """更新任务请求模型."""

    title: Optional[str] = Field(None, min_length=1, max_length=100, description="任务标题")
    description: Optional[str] = Field(None, max_length=500, description="任务描述")
    status: Optional[TaskStatus] = Field(None, description="任务状态")

    @field_validator("title")
    @classmethod
    def title_not_empty(cls, v: Optional[str]) -> Optional[str]:
        """验证标题不为空."""
        if v is not None and not v.strip():
            raise ValueError("任务标题不能为空")
        return v.strip() if v else v


class TaskQueryRequest(BaseModel):
    """任务列表查询请求模型."""

    page: int = Field(1, ge=1, description="页码")
    page_size: int = Field(10, ge=1, le=100, description="每页数量")
    status: Optional[TaskStatus] = Field(None, description="任务状态筛选")
    keyword: Optional[str] = Field(None, description="关键词搜索")
