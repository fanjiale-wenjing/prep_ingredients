"""用户食材业务服务."""

import logging
from datetime import date, timedelta

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from enums.save_type import SaveTypeEnum
from enums.unit import UnitEnum
from models.food import Food
from models.user_food import UserFood
from schemas.request.user_food import UserFoodCreateRequest, UserFoodListQuery
from schemas.response.user_food import (
    UserFoodDetailResponse,
    UserFoodGroup,
    UserFoodItem,
    UserFoodListResponse,
)
from utils.exceptions import NotFoundException

logger = logging.getLogger(__name__)


class UserFoodService:
    """用户食材业务服务类."""

    @classmethod
    async def list_user_foods(cls, session: AsyncSession, query: UserFoodListQuery) -> UserFoodListResponse:
        """获取用户食材列表.

        Args:
            session: 数据库会话
            query: 查询参数

        Returns:
            UserFoodListResponse: 按保存方式分组的食材列表
        """
        stmt = select(UserFood, Food).join(Food, UserFood.food_id == Food.food_id)
        if query.save_type:
            stmt = stmt.where(UserFood.save_type == query.save_type)
        stmt = stmt.order_by(UserFood.expire_date)

        result = await session.execute(stmt)
        rows = result.all()

        today = date.today()
        groups: dict[int, list[UserFoodItem]] = {}

        for uf, food in rows:
            remain_days = (uf.expire_date - today).days
            item = UserFoodItem(
                user_food_id=uf.user_food_id,
                food_id=uf.food_id,
                food_name=food.food_name,
                food_emoji=food.food_emoji,
                num=float(uf.num),
                unit=uf.unit,
                unit_label=UnitEnum.get_label(uf.unit),
                save_type=uf.save_type,
                save_type_label=SaveTypeEnum.get_label(uf.save_type),
                buy_date=uf.buy_date,
                expire_date=uf.expire_date,
                remain_days=remain_days,
                is_urgent=remain_days <= 2,
            )
            groups.setdefault(uf.save_type, []).append(item)

        group_list = [
            UserFoodGroup(
                save_type=st,
                save_type_label=SaveTypeEnum.get_label(st),
                items=groups[st],
            )
            for st in sorted(groups.keys())
        ]
        return UserFoodListResponse(groups=group_list)

    @classmethod
    async def get_expiring_foods(cls, session: AsyncSession) -> list[UserFoodItem]:
        """获取临期食材列表.

        Args:
            session: 数据库会话

        Returns:
            list[UserFoodItem]: 临期食材列表
        """
        today = date.today()
        deadline = today + timedelta(days=2)

        stmt = (
            select(UserFood, Food)
            .join(Food, UserFood.food_id == Food.food_id)
            .where(UserFood.expire_date <= deadline)
            .order_by(UserFood.expire_date)
        )
        result = await session.execute(stmt)
        rows = result.all()

        items = []
        for uf, food in rows:
            remain_days = (uf.expire_date - today).days
            items.append(
                UserFoodItem(
                    user_food_id=uf.user_food_id,
                    food_id=uf.food_id,
                    food_name=food.food_name,
                    food_emoji=food.food_emoji,
                    num=float(uf.num),
                    unit=uf.unit,
                    unit_label=UnitEnum.get_label(uf.unit),
                    save_type=uf.save_type,
                    save_type_label=SaveTypeEnum.get_label(uf.save_type),
                    buy_date=uf.buy_date,
                    expire_date=uf.expire_date,
                    remain_days=remain_days,
                    is_urgent=remain_days <= 2,
                )
            )
        return items

    @classmethod
    async def create_user_food(cls, session: AsyncSession, request: UserFoodCreateRequest) -> UserFoodDetailResponse:
        """创建用户食材.

        Args:
            session: 数据库会话
            request: 创建请求

        Returns:
            UserFoodDetailResponse: 创建结果
        """
        food_result = await session.execute(select(Food).where(Food.food_id == request.food_id))
        food = food_result.scalar_one_or_none()

        if not food:
            raise NotFoundException(f"食材不存在: id={request.food_id}")

        days_field = SaveTypeEnum.get_days_field(request.save_type)
        days = getattr(food, days_field, 7)
        expire_date = request.buy_date + timedelta(days=days)

        user_food = UserFood(
            food_id=request.food_id,
            num=request.num,
            unit=request.unit,
            save_type=request.save_type,
            buy_date=request.buy_date,
            expire_date=expire_date,
        )
        session.add(user_food)
        await session.commit()

        logger.info(f"UserFood created: id={user_food.user_food_id}")
        return UserFoodDetailResponse(user_food_id=user_food.user_food_id, expire_date=expire_date)

    @classmethod
    async def update_user_food(cls, session: AsyncSession, user_food_id: int, request: UserFoodCreateRequest) -> UserFoodDetailResponse:
        """更新用户食材.

        Args:
            session: 数据库会话
            user_food_id: 用户食材ID
            request: 更新请求

        Returns:
            UserFoodDetailResponse: 更新结果

        Raises:
            NotFoundException: 用户食材不存在时抛出
        """
        result = await session.execute(select(UserFood).where(UserFood.user_food_id == user_food_id))
        user_food = result.scalar_one_or_none()

        if not user_food:
            raise NotFoundException(f"用户食材不存在: id={user_food_id}")

        food_result = await session.execute(select(Food).where(Food.food_id == request.food_id))
        food = food_result.scalar_one_or_none()

        if not food:
            raise NotFoundException(f"食材不存在: id={request.food_id}")

        user_food.food_id = request.food_id
        user_food.num = request.num
        user_food.unit = request.unit
        user_food.save_type = request.save_type
        user_food.buy_date = request.buy_date

        days_field = SaveTypeEnum.get_days_field(request.save_type)
        days = getattr(food, days_field, 7)
        user_food.expire_date = request.buy_date + timedelta(days=days)

        await session.commit()
        logger.info(f"UserFood updated: id={user_food_id}")
        return UserFoodDetailResponse(user_food_id=user_food_id, expire_date=user_food.expire_date)

    @classmethod
    async def delete_user_food(cls, session: AsyncSession, user_food_id: int) -> None:
        """删除用户食材.

        Args:
            session: 数据库会话
            user_food_id: 用户食材ID

        Raises:
            NotFoundException: 用户食材不存在时抛出
        """
        result = await session.execute(select(UserFood).where(UserFood.user_food_id == user_food_id))
        user_food = result.scalar_one_or_none()

        if not user_food:
            raise NotFoundException(f"用户食材不存在: id={user_food_id}")

        await session.delete(user_food)
        await session.commit()
        logger.info(f"UserFood deleted: id={user_food_id}")
