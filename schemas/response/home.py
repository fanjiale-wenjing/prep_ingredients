"""首页相关响应数据模型."""

from datetime import date

from pydantic import BaseModel, Field


class ExpiringFoodItem(BaseModel):
    """临期食材项."""

    user_food_id: int = Field(..., description="用户食材ID")
    food_name: str = Field(..., description="食材名称")
    food_emoji: str = Field(..., description="食材Emoji")
    num: float = Field(..., description="剩余用量")
    unit: int = Field(..., description="单位枚举值")
    unit_label: str = Field(..., description="单位展示文本")
    save_type: int = Field(..., description="保存方式枚举值")
    save_type_label: str = Field(..., description="保存方式展示文本")
    expire_date: date = Field(..., description="保鲜截止日期")
    remain_days: int = Field(..., description="剩余天数")
    is_urgent: bool = Field(..., description="是否临期")


class ExpiringFoodResponse(BaseModel):
    """临期食材响应."""

    items: list[ExpiringFoodItem] = Field([], description="临期食材列表")
