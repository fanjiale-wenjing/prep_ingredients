"""菜谱相关响应数据模型."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class RecipeFoodResponse(BaseModel):
    """菜谱食材响应."""

    food_id: int = Field(..., description="食材ID")
    food_name: str = Field(..., description="食材名称")
    food_emoji: str = Field(..., description="食材Emoji")
    num: float = Field(..., description="用量")
    unit: int = Field(..., description="单位枚举值")
    unit_label: str = Field(..., description="单位展示文本")


class RecipeStepResponse(BaseModel):
    """菜谱步骤响应."""

    step_sort: int = Field(..., description="步骤排序号")
    step_content: str = Field(..., description="步骤内容")


class RecipeListItem(BaseModel):
    """菜谱列表项响应."""

    recipe_id: int = Field(..., description="菜谱ID")
    recipe_name: str = Field(..., description="菜名")
    category: int = Field(..., description="分类枚举值")
    category_label: str = Field(..., description="分类展示文本")
    difficulty: int = Field(..., description="难度枚举值")
    difficulty_label: str = Field(..., description="难度展示文本")
    cook_time: str = Field(..., description="烹饪时长")
    source_type: int = Field(..., description="来源枚举值")
    source_type_label: str = Field(..., description="来源展示文本")
    recipe_img_url: Optional[str] = Field(None, description="菜谱图片URL")


class RecipeDetailResponse(BaseModel):
    """菜谱详情响应."""

    recipe_id: int = Field(..., description="菜谱ID")
    recipe_name: str = Field(..., description="菜名")
    category: int = Field(..., description="分类枚举值")
    category_label: str = Field(..., description="分类展示文本")
    difficulty: int = Field(..., description="难度枚举值")
    difficulty_label: str = Field(..., description="难度展示文本")
    cook_time: str = Field(..., description="烹饪时长")
    source_type: int = Field(..., description="来源枚举值")
    source_type_label: str = Field(..., description="来源展示文本")
    recipe_img_url: Optional[str] = Field(None, description="菜谱图片URL")
    created_at: Optional[datetime] = Field(None, description="创建时间")
    updated_at: Optional[datetime] = Field(None, description="更新时间")
    foods: list[RecipeFoodResponse] = Field([], description="食材清单")
    steps: list[RecipeStepResponse] = Field([], description="烹饪步骤")
