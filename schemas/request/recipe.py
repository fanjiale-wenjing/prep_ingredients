"""菜谱相关请求数据模型."""

from typing import Optional

from pydantic import BaseModel, Field, field_validator


class RecipeFoodItem(BaseModel):
    """菜谱食材项."""

    food_id: int = Field(..., ge=1, description="食材ID")
    num: float = Field(..., gt=0, description="用量")
    unit: int = Field(..., ge=1, le=3, description="单位：1=g, 2=ml, 3=个")


class RecipeStepItem(BaseModel):
    """菜谱步骤项."""

    step_sort: int = Field(..., ge=1, description="步骤排序号")
    step_content: str = Field(..., min_length=1, description="步骤内容")


class RecipeCreateRequest(BaseModel):
    """创建菜谱请求模型."""

    recipe_name: str = Field(..., min_length=1, max_length=100, description="菜名")
    category: int = Field(..., ge=1, le=5, description="分类：1=家常菜, 2=快手菜, 3=汤品, 4=凉菜, 5=主食")
    difficulty: int = Field(..., ge=1, le=3, description="难度：1=简单, 2=中等, 3=困难")
    cook_time: str = Field(..., min_length=1, max_length=20, description="烹饪时长")
    recipe_img_url: Optional[str] = Field(None, max_length=500, description="菜谱图片URL")
    foods: list[RecipeFoodItem] = Field(..., min_length=1, description="食材清单")
    steps: list[RecipeStepItem] = Field(..., min_length=1, description="烹饪步骤")

    @field_validator("recipe_name")
    @classmethod
    def name_not_empty(cls, v: str) -> str:
        """验证菜名不为空."""
        if not v.strip():
            raise ValueError("菜名不能为空")
        return v.strip()


class RecipeListQuery(BaseModel):
    """菜谱列表查询参数."""

    category: Optional[int] = Field(None, ge=1, le=5, description="分类筛选")
    keyword: Optional[str] = Field(None, description="搜索关键词")
    page: int = Field(1, ge=1, description="页码")
    page_size: int = Field(10, ge=1, le=100, description="每页数量")
