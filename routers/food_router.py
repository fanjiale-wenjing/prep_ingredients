"""预设食材路由模块."""

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from db.session import get_db
from schemas.request.food import FoodSearchQuery
from schemas.response.base import BaseResponse
from schemas.response.food import FoodSearchResponse
from services.food_service import FoodService

router = APIRouter(prefix="/foods", tags=["预设食材"])


@router.get("/search", response_model=BaseResponse[FoodSearchResponse], summary="预设食材联想搜索")
async def search_foods(
    keyword: str = Query(..., min_length=1, description="搜索关键词"),
    limit: int = Query(10, ge=1, le=50, description="返回数量上限"),
    session: AsyncSession = Depends(get_db),
) -> BaseResponse[FoodSearchResponse]:
    """根据关键词搜索预设食材，供前端输入联想使用."""
    query = FoodSearchQuery(keyword=keyword, limit=limit)
    result = await FoodService.search_foods(session, query)
    return BaseResponse.success(data=result)
