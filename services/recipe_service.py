"""菜谱业务服务."""

import logging
from typing import Optional

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from enums.category import CategoryEnum
from enums.difficulty import DifficultyEnum
from enums.source_type import SourceTypeEnum
from enums.unit import UnitEnum
from models.food import Food
from models.recipe import Recipe, RecipeFood, RecipeStep
from schemas.request.recipe import RecipeCreateRequest, RecipeListQuery
from schemas.response.recipe import (
    RecipeDetailResponse,
    RecipeFoodResponse,
    RecipeListItem,
    RecipeStepResponse,
)
from utils.exceptions import BusinessException, NotFoundException

logger = logging.getLogger(__name__)


class RecipeService:
    """菜谱业务服务类."""

    @classmethod
    async def list_recipes(cls, session: AsyncSession, query: RecipeListQuery) -> tuple[list[RecipeListItem], int]:
        """查询菜谱列表.

        Args:
            session: 数据库会话
            query: 查询参数

        Returns:
            tuple: (菜谱列表, 总数)
        """
        stmt = select(Recipe)
        count_stmt = select(func.count(Recipe.recipe_id))

        if query.category:
            stmt = stmt.where(Recipe.category == query.category)
            count_stmt = count_stmt.where(Recipe.category == query.category)

        if query.keyword:
            stmt = stmt.where(Recipe.recipe_name.like(f"%{query.keyword}%"))
            count_stmt = count_stmt.where(Recipe.recipe_name.like(f"%{query.keyword}%"))

        total_result = await session.execute(count_stmt)
        total = total_result.scalar_one()

        stmt = stmt.offset((query.page - 1) * query.page_size).limit(query.page_size)
        result = await session.execute(stmt)
        recipes = result.scalars().all()

        items = [
            RecipeListItem(
                recipe_id=r.recipe_id,
                recipe_name=r.recipe_name,
                category=r.category,
                category_label=CategoryEnum.get_label(r.category),
                difficulty=r.difficulty,
                difficulty_label=DifficultyEnum.get_label(r.difficulty),
                cook_time=r.cook_time,
                source_type=r.source_type,
                source_type_label=SourceTypeEnum.get_label(r.source_type),
                recipe_img_url=r.recipe_img_url,
            )
            for r in recipes
        ]
        return items, total

    @classmethod
    async def get_recipe_detail(cls, session: AsyncSession, recipe_id: int) -> RecipeDetailResponse:
        """获取菜谱详情.

        Args:
            session: 数据库会话
            recipe_id: 菜谱ID

        Returns:
            RecipeDetailResponse: 菜谱详情

        Raises:
            NotFoundException: 菜谱不存在时抛出
        """
        stmt = (
            select(Recipe)
            .where(Recipe.recipe_id == recipe_id)
            .options(selectinload(Recipe.foods), selectinload(Recipe.steps))
        )
        result = await session.execute(stmt)
        recipe = result.scalar_one_or_none()

        if not recipe:
            raise NotFoundException(f"菜谱不存在: id={recipe_id}")

        foods = []
        for rf in recipe.foods:
            food_result = await session.execute(select(Food).where(Food.food_id == rf.food_id))
            food = food_result.scalar_one_or_none()
            if food:
                foods.append(
                    RecipeFoodResponse(
                        food_id=rf.food_id,
                        food_name=food.food_name,
                        food_emoji=food.food_emoji,
                        num=float(rf.num),
                        unit=rf.unit,
                        unit_label=UnitEnum.get_label(rf.unit),
                    )
                )

        steps = [
            RecipeStepResponse(step_sort=s.step_sort, step_content=s.step_content)
            for s in sorted(recipe.steps, key=lambda x: x.step_sort)
        ]

        return RecipeDetailResponse(
            recipe_id=recipe.recipe_id,
            recipe_name=recipe.recipe_name,
            category=recipe.category,
            category_label=CategoryEnum.get_label(recipe.category),
            difficulty=recipe.difficulty,
            difficulty_label=DifficultyEnum.get_label(recipe.difficulty),
            cook_time=recipe.cook_time,
            source_type=recipe.source_type,
            source_type_label=SourceTypeEnum.get_label(recipe.source_type),
            recipe_img_url=recipe.recipe_img_url,
            created_at=recipe.created_at,
            updated_at=recipe.updated_at,
            foods=foods,
            steps=steps,
        )

    @classmethod
    async def create_recipe(cls, session: AsyncSession, request: RecipeCreateRequest) -> int:
        """创建菜谱.

        Args:
            session: 数据库会话
            request: 创建请求

        Returns:
            int: 新建菜谱ID
        """
        recipe = Recipe(
            recipe_name=request.recipe_name,
            category=request.category,
            difficulty=request.difficulty,
            cook_time=request.cook_time,
            source_type=SourceTypeEnum.CUSTOM.value,
            recipe_img_url=request.recipe_img_url,
        )
        session.add(recipe)
        await session.flush()

        for food_item in request.foods:
            rf = RecipeFood(
                recipe_id=recipe.recipe_id,
                food_id=food_item.food_id,
                num=food_item.num,
                unit=food_item.unit,
            )
            session.add(rf)

        for step_item in request.steps:
            rs = RecipeStep(
                recipe_id=recipe.recipe_id,
                step_sort=step_item.step_sort,
                step_content=step_item.step_content,
            )
            session.add(rs)

        await session.commit()
        logger.info(f"Recipe created: id={recipe.recipe_id}, name={request.recipe_name}")
        return recipe.recipe_id

    @classmethod
    async def update_recipe(cls, session: AsyncSession, recipe_id: int, request: RecipeCreateRequest) -> int:
        """更新菜谱.

        Args:
            session: 数据库会话
            recipe_id: 菜谱ID
            request: 更新请求

        Returns:
            int: 菜谱ID

        Raises:
            NotFoundException: 菜谱不存在时抛出
            BusinessException: 预设菜谱不可编辑
        """
        result = await session.execute(select(Recipe).where(Recipe.recipe_id == recipe_id))
        recipe = result.scalar_one_or_none()

        if not recipe:
            raise NotFoundException(f"菜谱不存在: id={recipe_id}")

        if recipe.source_type == SourceTypeEnum.PRESET.value:
            raise BusinessException("预设菜谱不可编辑")

        recipe.recipe_name = request.recipe_name
        recipe.category = request.category
        recipe.difficulty = request.difficulty
        recipe.cook_time = request.cook_time
        recipe.recipe_img_url = request.recipe_img_url

        await session.execute(
            select(RecipeFood).where(RecipeFood.recipe_id == recipe_id)
        )
        await session.execute(
            select(RecipeStep).where(RecipeStep.recipe_id == recipe_id)
        )

        for food_item in request.foods:
            rf = RecipeFood(
                recipe_id=recipe_id,
                food_id=food_item.food_id,
                num=food_item.num,
                unit=food_item.unit,
            )
            session.add(rf)

        for step_item in request.steps:
            rs = RecipeStep(
                recipe_id=recipe_id,
                step_sort=step_item.step_sort,
                step_content=step_item.step_content,
            )
            session.add(rs)

        await session.commit()
        logger.info(f"Recipe updated: id={recipe_id}")
        return recipe_id

    @classmethod
    async def delete_recipe(cls, session: AsyncSession, recipe_id: int) -> None:
        """删除菜谱.

        Args:
            session: 数据库会话
            recipe_id: 菜谱ID

        Raises:
            NotFoundException: 菜谱不存在时抛出
            BusinessException: 预设菜谱不可删除
        """
        result = await session.execute(select(Recipe).where(Recipe.recipe_id == recipe_id))
        recipe = result.scalar_one_or_none()

        if not recipe:
            raise NotFoundException(f"菜谱不存在: id={recipe_id}")

        if recipe.source_type == SourceTypeEnum.PRESET.value:
            raise BusinessException("预设菜谱不可删除")

        await session.delete(recipe)
        await session.commit()
        logger.info(f"Recipe deleted: id={recipe_id}")
