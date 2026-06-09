"""准备清单相关请求数据模型."""

from datetime import date

from pydantic import BaseModel, Field


class PlanCreateRequest(BaseModel):
    """添加菜品至准备清单请求."""

    recipe_id: int = Field(..., ge=1, description="菜谱ID")
    cook_date: date = Field(..., description="制作日期")
    meal_type: int = Field(..., ge=1, le=3, description="餐次：1=早饭, 2=午饭, 3=晚饭")


class PurchaseItem(BaseModel):
    """采购食材项."""

    food_id: int = Field(..., ge=1, description="食材ID")
    num: float = Field(..., gt=0, description="用量")
    unit: int = Field(..., ge=1, le=3, description="单位：1=g, 2=ml, 3=个")
    save_type: int = Field(..., ge=1, le=3, description="保存方式：1=冷藏, 2=冷冻, 3=常温")
    buy_date: date = Field(..., description="购买日期")


class PurchaseConfirmRequest(BaseModel):
    """确认采购完成请求."""

    items: list[PurchaseItem] = Field(..., min_length=1, description="采购食材列表")
