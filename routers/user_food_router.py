"""用户食材路由模块."""

from fastapi import APIRouter, Depends, Path, Query
from sqlalchemy.ext.asyncio import AsyncSession

from db.session import get_db
from schemas.request.user_food import UserFoodCreateRequest, UserFoodListQuery
from schemas.response.base import BaseResponse
from schemas.response.user_food import UserFoodDetailResponse, UserFoodListResponse
from services.user_food_service import UserFoodService

router = APIRouter(prefix="/user-foods", tags=["我的食材"])


@router.get("", response_model=BaseResponse[UserFoodListResponse], summary="获取用户食材列表")
async def list_user_foods(
    save_type: int = Query(None, ge=1, le=3, description="按保存方式筛选"),
    session: AsyncSession = Depends(get_db),
) -> BaseResponse[UserFoodListResponse]:
    """按保存方式分组展示用户食材，包含保鲜倒计时."""
    query = UserFoodListQuery(save_type=save_type)
    result = await UserFoodService.list_user_foods(session, query)
    return BaseResponse.success(data=result)


@router.post("", response_model=BaseResponse[UserFoodDetailResponse], summary="新增用户食材")
async def create_user_food(
    request: UserFoodCreateRequest,
    session: AsyncSession = Depends(get_db),
) -> BaseResponse[UserFoodDetailResponse]:
    """手动添加食材至食材库，自动计算保鲜截止日期."""
    result = await UserFoodService.create_user_food(session, request)
    return BaseResponse.success(data=result, msg="添加成功")


@router.put("/{user_food_id}", response_model=BaseResponse[UserFoodDetailResponse], summary="编辑用户食材")
async def update_user_food(
    request: UserFoodCreateRequest,
    user_food_id: int = Path(..., ge=1, description="用户食材ID"),
    session: AsyncSession = Depends(get_db),
) -> BaseResponse[UserFoodDetailResponse]:
    """修改已有食材信息，保存方式/日期变更时重算保鲜截止日期."""
    result = await UserFoodService.update_user_food(session, user_food_id, request)
    return BaseResponse.success(data=result, msg="更新成功")


@router.delete("/{user_food_id}", response_model=BaseResponse[None], summary="删除用户食材")
async def delete_user_food(
    user_food_id: int = Path(..., ge=1, description="用户食材ID"),
    session: AsyncSession = Depends(get_db),
) -> BaseResponse[None]:
    """删除指定的用户食材."""
    await UserFoodService.delete_user_food(session, user_food_id)
    return BaseResponse.success(msg="删除成功")
