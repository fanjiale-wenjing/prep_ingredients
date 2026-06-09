"""准备清单 ORM 模型."""

from datetime import datetime

from sqlalchemy import DATETIME, DATE, Integer, SmallInteger
from sqlalchemy.orm import Mapped, mapped_column

from db.base import Base


class Plan(Base):
    """准备清单表."""

    __tablename__ = "plan"
    __table_args__ = {"comment": "准备清单表"}

    plan_id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True, comment="计划唯一标识"
    )
    recipe_id: Mapped[int] = mapped_column(
        Integer, nullable=False, comment="关联菜谱 ID"
    )
    cook_date: Mapped[datetime] = mapped_column(
        DATE, nullable=False, comment="制作日期"
    )
    meal_type: Mapped[int] = mapped_column(
        SmallInteger, nullable=False, default=1, comment="餐次：1=早饭, 2=午饭, 3=晚饭"
    )
    create_time: Mapped[datetime] = mapped_column(
        DATETIME, nullable=False, default=datetime.now, comment="加入清单时间"
    )
