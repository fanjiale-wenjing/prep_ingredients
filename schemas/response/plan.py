"""准备清单相关响应数据模型."""

from datetime import date
from typing import Optional

from pydantic import BaseModel, Field


class PlanRecipeItem(BaseModel):
    """计划中的菜谱项."""

    plan_id: int = Field(..., description="计划ID")
    recipe_id: int = Field(..., description="菜谱ID")
    recipe_name: str = Field(..., description="菜名")
    recipe_img_url: Optional[str] = Field(None, description="菜谱图片URL")
    cook_date: date = Field(..., description="制作日期")
    meal_type: int = Field(..., description="餐次枚举值")
    meal_label: str = Field(..., description="餐次展示文本")


class ShoppingListItem(BaseModel):
    """采购清单项."""

    food_id: int = Field(..., description="食材ID")
    food_name: str = Field(..., description="食材名称")
    food_emoji: str = Field(..., description="食材Emoji")
    num: float = Field(..., description="总用量")
    unit: int = Field(..., description="单位枚举值")
    unit_label: str = Field(..., description="单位展示文本")


class PlanListResponse(BaseModel):
    """准备清单响应."""

    recipes: list[PlanRecipeItem] = Field([], description="已选菜谱列表")
    shopping_list: list[ShoppingListItem] = Field([], description="采购清单")


class PlanGroupItem(BaseModel):
    """计划分组项."""

    group_date: date = Field(..., description="日期")
    date_label: str = Field(..., description="日期展示标签")
    items: list[PlanRecipeItem] = Field([], description="该日期下的计划列表")


class HomePlanResponse(BaseModel):
    """首页食谱计划响应."""

    groups: list[PlanGroupItem] = Field([], description="按日期分组的数据")
