"""准备清单路由模块."""

from fastapi import APIRouter, Depends, Path
from sqlalchemy.ext.asyncio import AsyncSession

from db.session import get_db
from schemas.request.plan import PlanCreateRequest, PurchaseConfirmRequest
from schemas.response.base import BaseResponse
from schemas.response.plan import PlanListResponse, ShoppingListItem
from services.plan_service import PlanService

router = APIRouter(prefix="/plans", tags=["准备清单"])


@router.get("", response_model=BaseResponse[PlanListResponse], summary="获取准备清单")
async def get_plans(session: AsyncSession = Depends(get_db)) -> BaseResponse[PlanListResponse]:
    """获取当前准备清单中的菜品列表及自动汇总的采购清单."""
    result = await PlanService.get_plans(session)
    return BaseResponse.success(data=result)


@router.post("", response_model=BaseResponse[dict], summary="添加菜品至准备清单")
async def add_plan(
    request: PlanCreateRequest,
    session: AsyncSession = Depends(get_db),
) -> BaseResponse[dict]:
    """将菜谱加入准备清单，指定制作日期和餐次."""
    plan_id = await PlanService.add_plan(session, request)
    return BaseResponse.success(data={"plan_id": plan_id}, msg="添加成功")


@router.delete("/{plan_id}", response_model=BaseResponse[list[ShoppingListItem]], summary="移除准备清单菜品")
async def remove_plan(
    plan_id: int = Path(..., ge=1, description="计划ID"),
    session: AsyncSession = Depends(get_db),
) -> BaseResponse[list[ShoppingListItem]]:
    """从准备清单中移除指定菜品，同步更新采购清单."""
    shopping_list = await PlanService.remove_plan(session, plan_id)
    return BaseResponse.success(data=shopping_list, msg="移除成功")


@router.delete("", response_model=BaseResponse[None], summary="清空准备清单")
async def clear_plans(session: AsyncSession = Depends(get_db)) -> BaseResponse[None]:
    """清空全部已选菜品和采购清单."""
    await PlanService.clear_plans(session)
    return BaseResponse.success(msg="清空成功")


@router.post("/confirm", response_model=BaseResponse[dict], summary="确认采购完成")
async def confirm_purchase(
    request: PurchaseConfirmRequest,
    session: AsyncSession = Depends(get_db),
) -> BaseResponse[dict]:
    """完成采购后提交确认，系统自动将食材录入食材库并清空准备清单."""
    added_count = await PlanService.confirm_purchase(session, request)
    return BaseResponse.success(data={"added_count": added_count}, msg="采购完成")
