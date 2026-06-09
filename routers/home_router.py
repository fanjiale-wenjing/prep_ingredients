"""首页路由模块."""

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from db.session import get_db
from schemas.response.base import BaseResponse
from schemas.response.home import ExpiringFoodResponse
from schemas.response.plan import HomePlanResponse
from services.plan_service import PlanService
from services.user_food_service import UserFoodService

router = APIRouter(prefix="/home", tags=["首页"])


@router.get("/plans", response_model=BaseResponse[HomePlanResponse], summary="获取食谱计划")
async def get_home_plans(session: AsyncSession = Depends(get_db)) -> BaseResponse[HomePlanResponse]:
    """获取按日期和餐次分组的食谱计划列表."""
    result = await PlanService.get_home_plans(session)
    return BaseResponse.success(data=result)


@router.get("/expiring", response_model=BaseResponse[ExpiringFoodResponse], summary="获取临期食材提醒")
async def get_expiring_foods(session: AsyncSession = Depends(get_db)) -> BaseResponse[ExpiringFoodResponse]:
    """获取2天内即将过期的食材列表."""
    items = await UserFoodService.get_expiring_foods(session)
    return BaseResponse.success(data=ExpiringFoodResponse(items=items))
