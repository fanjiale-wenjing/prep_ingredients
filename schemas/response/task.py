"""任务相关响应数据模型."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field

from enums import TaskStatus


class TaskResponse(BaseModel):
    """任务详情响应模型."""

    id: int = Field(..., description="任务ID")
    title: str = Field(..., description="任务标题")
    description: Optional[str] = Field(None, description="任务描述")
    status: TaskStatus = Field(..., description="任务状态")
    created_at: datetime = Field(..., description="创建时间")
    updated_at: datetime = Field(..., description="更新时间")


class TaskListResponse(BaseModel):
    """任务列表响应模型."""

    total: int = Field(..., description="总数")
    page: int = Field(..., description="当前页码")
    page_size: int = Field(..., description="每页数量")
    items: list[TaskResponse] = Field(..., description="任务列表")
