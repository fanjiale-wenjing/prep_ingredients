"""菜谱路由模块."""

from fastapi import APIRouter, Depends, Path
from sqlalchemy.ext.asyncio import AsyncSession

from db.session import get_db
from schemas.request.recipe import RecipeCreateRequest, RecipeListQuery
from schemas.response.base import BaseResponse, PageData
from schemas.response.recipe import RecipeDetailResponse, RecipeListItem
from services.recipe_service import RecipeService

router = APIRouter(prefix="/recipes", tags=["菜谱"])


@router.get("", response_model=BaseResponse[PageData[RecipeListItem]], summary="获取菜谱列表")
async def list_recipes(
    query: RecipeListQuery = Depends(),
    session: AsyncSession = Depends(get_db),
) -> BaseResponse[PageData[RecipeListItem]]:
    """支持分类筛选和名称模糊搜索的菜谱列表."""
    items, total = await RecipeService.list_recipes(session, query)
    return BaseResponse.success(
        data=PageData(total=total, page=query.page, page_size=query.page_size, items=items)
    )


@router.get("/{recipe_id}", response_model=BaseResponse[RecipeDetailResponse], summary="获取菜谱详情")
async def get_recipe_detail(
    recipe_id: int = Path(..., ge=1, description="菜谱ID"),
    session: AsyncSession = Depends(get_db),
) -> BaseResponse[RecipeDetailResponse]:
    """获取指定菜谱的完整信息，包含食材清单和烹饪步骤."""
    result = await RecipeService.get_recipe_detail(session, recipe_id)
    return BaseResponse.success(data=result)


@router.post("", response_model=BaseResponse[dict], summary="新增自建菜谱")
async def create_recipe(
    request: RecipeCreateRequest,
    session: AsyncSession = Depends(get_db),
) -> BaseResponse[dict]:
    """创建用户自定义菜谱."""
    recipe_id = await RecipeService.create_recipe(session, request)
    return BaseResponse.success(data={"recipe_id": recipe_id}, msg="菜谱创建成功")


@router.put("/{recipe_id}", response_model=BaseResponse[dict], summary="编辑自建菜谱")
async def update_recipe(
    request: RecipeCreateRequest,
    recipe_id: int = Path(..., ge=1, description="菜谱ID"),
    session: AsyncSession = Depends(get_db),
) -> BaseResponse[dict]:
    """修改用户自定义菜谱信息."""
    await RecipeService.update_recipe(session, recipe_id, request)
    return BaseResponse.success(data={"recipe_id": recipe_id}, msg="菜谱更新成功")


@router.delete("/{recipe_id}", response_model=BaseResponse[None], summary="删除自建菜谱")
async def delete_recipe(
    recipe_id: int = Path(..., ge=1, description="菜谱ID"),
    session: AsyncSession = Depends(get_db),
) -> BaseResponse[None]:
    """删除用户自定义菜谱."""
    await RecipeService.delete_recipe(session, recipe_id)
    return BaseResponse.success(msg="菜谱删除成功")
