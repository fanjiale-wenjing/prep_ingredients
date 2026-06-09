"""预设食材相关响应数据模型."""

from pydantic import BaseModel, Field


class FoodSearchItem(BaseModel):
    """食材搜索项."""

    food_id: int = Field(..., description="食材ID")
    food_name: str = Field(..., description="食材名称")
    food_emoji: str = Field(..., description="食材Emoji")
    cold_days: int = Field(..., description="冷藏保鲜天数")
    freeze_days: int = Field(..., description="冷冻保鲜天数")
    normal_days: int = Field(..., description="常温保鲜天数")
    default_save_type: int = Field(..., description="默认保存方式")
    default_save_type_label: str = Field(..., description="默认保存方式展示文本")


class FoodSearchResponse(BaseModel):
    """食材搜索响应."""

    items: list[FoodSearchItem] = Field([], description="食材列表")
