"""预设食材业务服务."""

from typing import Optional

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from enums.save_type import SaveTypeEnum
from models.food import Food
from schemas.request.food import FoodSearchQuery
from schemas.response.food import FoodSearchItem, FoodSearchResponse


class FoodService:
    """预设食材业务服务类."""

    @classmethod
    async def search_foods(cls, session: AsyncSession, query: FoodSearchQuery) -> FoodSearchResponse:
        """搜索预设食材.

        Args:
            session: 数据库会话
            query: 搜索查询参数

        Returns:
            FoodSearchResponse: 搜索结果
        """
        stmt = select(Food).where(Food.food_name.like(f"%{query.keyword}%")).limit(query.limit)
        result = await session.execute(stmt)
        foods = result.scalars().all()

        items = [
            FoodSearchItem(
                food_id=f.food_id,
                food_name=f.food_name,
                food_emoji=f.food_emoji,
                cold_days=f.cold_days,
                freeze_days=f.freeze_days,
                normal_days=f.normal_days,
                default_save_type=f.default_save_type,
                default_save_type_label=SaveTypeEnum.get_label(f.default_save_type),
            )
            for f in foods
        ]
        return FoodSearchResponse(items=items)

    @classmethod
    async def get_food_by_id(cls, session: AsyncSession, food_id: int) -> Optional[Food]:
        """根据ID获取食材.

        Args:
            session: 数据库会话
            food_id: 食材ID

        Returns:
            Optional[Food]: 食材对象或None
        """
        result = await session.execute(select(Food).where(Food.food_id == food_id))
        return result.scalar_one_or_none()
