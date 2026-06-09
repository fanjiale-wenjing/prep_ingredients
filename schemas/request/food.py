"""预设食材相关请求数据模型."""

from pydantic import BaseModel, Field


class FoodSearchQuery(BaseModel):
    """食材搜索查询参数."""

    keyword: str = Field(..., min_length=1, description="搜索关键词")
    limit: int = Field(10, ge=1, le=50, description="返回数量上限")
