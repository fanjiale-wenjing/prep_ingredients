"""用户食材相关请求数据模型."""

from datetime import date
from typing import Optional

from pydantic import BaseModel, Field


class UserFoodCreateRequest(BaseModel):
    """创建用户食材请求."""

    food_id: int = Field(..., ge=1, description="食材ID")
    num: float = Field(..., gt=0, description="用量")
    unit: int = Field(..., ge=1, le=3, description="单位：1=g, 2=ml, 3=个")
    save_type: int = Field(..., ge=1, le=3, description="保存方式：1=冷藏, 2=冷冻, 3=常温")
    buy_date: date = Field(..., description="购买日期")


class UserFoodListQuery(BaseModel):
    """用户食材列表查询参数."""

    save_type: Optional[int] = Field(None, ge=1, le=3, description="按保存方式筛选")
