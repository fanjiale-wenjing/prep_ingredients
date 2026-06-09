"""菜谱 ORM 模型."""

from datetime import datetime

from sqlalchemy import DATETIME, DECIMAL, ForeignKey, Integer, SmallInteger, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from db.base import Base


class Recipe(Base):
    """用户菜谱表."""

    __tablename__ = "recipe"
    __table_args__ = {"comment": "用户菜谱表"}

    recipe_id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True, comment="菜谱唯一标识"
    )
    recipe_name: Mapped[str] = mapped_column(
        String(100), nullable=False, comment="菜名"
    )
    category: Mapped[int] = mapped_column(
        SmallInteger, nullable=False, default=1, comment="分类：1=家常菜, 2=快手菜, 3=汤品, 4=凉菜, 5=主食"
    )
    difficulty: Mapped[int] = mapped_column(
        SmallInteger, nullable=False, default=1, comment="难度：1=简单, 2=中等, 3=困难"
    )
    cook_time: Mapped[str] = mapped_column(
        String(20), nullable=False, comment="烹饪时长"
    )
    source_type: Mapped[int] = mapped_column(
        SmallInteger, nullable=False, default=1, comment="来源：1=预设, 2=自建"
    )
    recipe_img_url: Mapped[str | None] = mapped_column(
        String(500), nullable=True, comment="菜谱图片 URL"
    )
    created_at: Mapped[datetime] = mapped_column(
        DATETIME, nullable=False, default=datetime.now, comment="创建时间"
    )
    updated_at: Mapped[datetime] = mapped_column(
        DATETIME,
        nullable=False,
        default=datetime.now,
        onupdate=datetime.now,
        comment="更新时间",
    )

    foods: Mapped[list["RecipeFood"]] = relationship(
        "RecipeFood", back_populates="recipe", cascade="all, delete-orphan"
    )
    steps: Mapped[list["RecipeStep"]] = relationship(
        "RecipeStep", back_populates="recipe", cascade="all, delete-orphan", order_by="RecipeStep.step_sort"
    )


class RecipeFood(Base):
    """菜谱-食材关联表."""

    __tablename__ = "recipe_food"
    __table_args__ = {"comment": "菜谱-食材关联表"}

    rel_id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True, comment="关联唯一标识"
    )
    recipe_id: Mapped[int] = mapped_column(
        ForeignKey("recipe.recipe_id"), nullable=False, comment="关联菜谱 ID"
    )
    food_id: Mapped[int] = mapped_column(
        Integer, nullable=False, comment="关联食材 ID"
    )
    num: Mapped[float] = mapped_column(
        DECIMAL(10, 1), nullable=False, comment="食材用量"
    )
    unit: Mapped[int] = mapped_column(
        SmallInteger, nullable=False, default=1, comment="单位：1=g, 2=ml, 3=个"
    )

    recipe: Mapped["Recipe"] = relationship("Recipe", back_populates="foods")


class RecipeStep(Base):
    """菜谱步骤表."""

    __tablename__ = "recipe_step"
    __table_args__ = {"comment": "菜谱步骤表"}

    step_id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True, comment="步骤唯一标识"
    )
    recipe_id: Mapped[int] = mapped_column(
        ForeignKey("recipe.recipe_id"), nullable=False, comment="关联菜谱 ID"
    )
    step_sort: Mapped[int] = mapped_column(
        Integer, nullable=False, comment="步骤排序号"
    )
    step_content: Mapped[str] = mapped_column(
        Text, nullable=False, comment="步骤内容"
    )

    recipe: Mapped["Recipe"] = relationship("Recipe", back_populates="steps")
