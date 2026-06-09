"""用户食材相关响应数据模型."""

from datetime import date
from typing import Optional

from pydantic import BaseModel, Field


class UserFoodItem(BaseModel):
    """用户食材项."""

    user_food_id: int = Field(..., description="用户食材ID")
    food_id: int = Field(..., description="食材ID")
    food_name: str = Field(..., description="食材名称")
    food_emoji: str = Field(..., description="食材Emoji")
    num: float = Field(..., description="剩余用量")
    unit: int = Field(..., description="单位枚举值")
    unit_label: str = Field(..., description="单位展示文本")
    save_type: int = Field(..., description="保存方式枚举值")
    save_type_label: str = Field(..., description="保存方式展示文本")
    buy_date: date = Field(..., description="购买日期")
    expire_date: date = Field(..., description="保鲜截止日期")
    remain_days: int = Field(..., description="剩余天数")
    is_urgent: bool = Field(..., description="是否临期")


class UserFoodGroup(BaseModel):
    """用户食材分组."""

    save_type: int = Field(..., description="保存方式枚举值")
    save_type_label: str = Field(..., description="保存方式展示文本")
    items: list[UserFoodItem] = Field([], description="食材列表")


class UserFoodListResponse(BaseModel):
    """用户食材列表响应."""

    groups: list[UserFoodGroup] = Field([], description="按保存方式分组的数据")


class UserFoodDetailResponse(BaseModel):
    """用户食材详情响应."""

    user_food_id: int = Field(..., description="用户食材ID")
    expire_date: date = Field(..., description="保鲜截止日期")
