"""准备清单业务服务."""

import logging
from datetime import date, datetime, timedelta

from sqlalchemy import delete, func, select
from sqlalchemy.ext.asyncio import AsyncSession

from enums.meal_type import MealTypeEnum
from enums.save_type import SaveTypeEnum
from enums.unit import UnitEnum
from models.food import Food
from models.plan import Plan
from models.recipe import Recipe
from models.recipe import RecipeFood
from models.user_food import UserFood
from schemas.request.plan import PlanCreateRequest, PurchaseConfirmRequest
from schemas.response.plan import (
    HomePlanResponse,
    PlanGroupItem,
    PlanListResponse,
    PlanRecipeItem,
    ShoppingListItem,
)
from utils.exceptions import NotFoundException

logger = logging.getLogger(__name__)


class PlanService:
    """准备清单业务服务类."""

    @classmethod
    async def get_home_plans(cls, session: AsyncSession) -> HomePlanResponse:
        """获取首页食谱计划.

        Args:
            session: 数据库会话

        Returns:
            HomePlanResponse: 按日期分组的计划列表
        """
        stmt = (
            select(Plan, Recipe)
            .join(Recipe, Plan.recipe_id == Recipe.recipe_id)
            .order_by(Plan.cook_date, Plan.meal_type)
        )
        result = await session.execute(stmt)
        rows = result.all()

        date_groups: dict[date, list[PlanRecipeItem]] = {}
        for plan, recipe in rows:
            item = PlanRecipeItem(
                plan_id=plan.plan_id,
                recipe_id=recipe.recipe_id,
                recipe_name=recipe.recipe_name,
                recipe_img_url=recipe.recipe_img_url,
                cook_date=plan.cook_date,
                meal_type=plan.meal_type,
                meal_label=MealTypeEnum.get_label(plan.meal_type),
            )
            date_groups.setdefault(plan.cook_date, []).append(item)

        today = date.today()
        groups = []
        for cook_date in sorted(date_groups.keys()):
            delta = (cook_date - today).days
            if delta == 0:
                label = f"今天 {cook_date.strftime('%m/%d')}"
            elif delta == 1:
                label = f"明天 {cook_date.strftime('%m/%d')}"
            else:
                label = cook_date.strftime("%m/%d")

            groups.append(
                PlanGroupItem(
                    group_date=cook_date,
                    date_label=label,
                    items=date_groups[cook_date],
                )
            )

        return HomePlanResponse(groups=groups)

    @classmethod
    async def add_plan(cls, session: AsyncSession, request: PlanCreateRequest) -> int:
        """添加菜品至准备清单.

        Args:
            session: 数据库会话
            request: 添加请求

        Returns:
            int: 计划ID
        """
        plan = Plan(
            recipe_id=request.recipe_id,
            cook_date=request.cook_date,
            meal_type=request.meal_type,
        )
        session.add(plan)
        await session.commit()
        logger.info(f"Plan added: id={plan.plan_id}, recipe_id={request.recipe_id}")
        return plan.plan_id

    @classmethod
    async def get_plans(cls, session: AsyncSession) -> PlanListResponse:
        """获取准备清单及采购清单.

        Args:
            session: 数据库会话

        Returns:
            PlanListResponse: 准备清单和采购清单
        """
        stmt = (
            select(Plan, Recipe)
            .join(Recipe, Plan.recipe_id == Recipe.recipe_id)
            .order_by(Plan.cook_date, Plan.meal_type)
        )
        result = await session.execute(stmt)
        rows = result.all()

        recipes = []
        recipe_ids = []
        for plan, recipe in rows:
            recipes.append(
                PlanRecipeItem(
                    plan_id=plan.plan_id,
                    recipe_id=recipe.recipe_id,
                    recipe_name=recipe.recipe_name,
                    recipe_img_url=recipe.recipe_img_url,
                    cook_date=plan.cook_date,
                    meal_type=plan.meal_type,
                    meal_label=MealTypeEnum.get_label(plan.meal_type),
                )
            )
            recipe_ids.append(recipe.recipe_id)

        shopping_list = []
        if recipe_ids:
            shopping_list = await cls._build_shopping_list(session, recipe_ids)

        return PlanListResponse(recipes=recipes, shopping_list=shopping_list)

    @classmethod
    async def _build_shopping_list(cls, session: AsyncSession, recipe_ids: list[int]) -> list[ShoppingListItem]:
        """构建采购清单.

        Args:
            session: 数据库会话
            recipe_ids: 菜谱ID列表

        Returns:
            list[ShoppingListItem]: 合并后的采购清单
        """
        stmt = (
            select(RecipeFood.food_id, RecipeFood.unit, func.sum(RecipeFood.num).label("total_num"))
            .where(RecipeFood.recipe_id.in_(recipe_ids))
            .group_by(RecipeFood.food_id, RecipeFood.unit)
        )
        result = await session.execute(stmt)
        rows = result.all()

        items = []
        for food_id, unit, total_num in rows:
            food_result = await session.execute(select(Food).where(Food.food_id == food_id))
            food = food_result.scalar_one_or_none()
            if food:
                items.append(
                    ShoppingListItem(
                        food_id=food_id,
                        food_name=food.food_name,
                        food_emoji=food.food_emoji,
                        num=float(total_num),
                        unit=unit,
                        unit_label=UnitEnum.get_label(unit),
                    )
                )
        return items

    @classmethod
    async def remove_plan(cls, session: AsyncSession, plan_id: int) -> list[ShoppingListItem]:
        """移除准备清单菜品.

        Args:
            session: 数据库会话
            plan_id: 计划ID

        Returns:
            list[ShoppingListItem]: 更新后的采购清单

        Raises:
            NotFoundException: 计划不存在时抛出
        """
        result = await session.execute(select(Plan).where(Plan.plan_id == plan_id))
        plan = result.scalar_one_or_none()

        if not plan:
            raise NotFoundException(f"计划不存在: id={plan_id}")

        await session.delete(plan)
        await session.commit()

        remaining = await session.execute(select(Plan.recipe_id))
        recipe_ids = [r for r in remaining.scalars().all()]

        if recipe_ids:
            return await cls._build_shopping_list(session, recipe_ids)
        return []

    @classmethod
    async def clear_plans(cls, session: AsyncSession) -> None:
        """清空准备清单.

        Args:
            session: 数据库会话
        """
        await session.execute(delete(Plan))
        await session.commit()
        logger.info("All plans cleared")

    @classmethod
    async def confirm_purchase(cls, session: AsyncSession, request: PurchaseConfirmRequest) -> int:
        """确认采购完成.

        Args:
            session: 数据库会话
            request: 采购确认请求

        Returns:
            int: 添加的食材数量
        """
        for item in request.items:
            food_result = await session.execute(select(Food).where(Food.food_id == item.food_id))
            food = food_result.scalar_one_or_none()

            if not food:
                continue

            days_field = SaveTypeEnum.get_days_field(item.save_type)
            days = getattr(food, days_field, 7)
            expire_date = item.buy_date + timedelta(days=days)

            user_food = UserFood(
                food_id=item.food_id,
                num=item.num,
                unit=item.unit,
                save_type=item.save_type,
                buy_date=item.buy_date,
                expire_date=expire_date,
            )
            session.add(user_food)

        await session.execute(delete(Plan))
        await session.commit()
        logger.info(f"Purchase confirmed: {len(request.items)} items added")
        return len(request.items)
