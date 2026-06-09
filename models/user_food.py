"""用户食材 ORM 模型."""

from datetime import datetime

from sqlalchemy import DATE, DATETIME, DECIMAL, Integer, SmallInteger
from sqlalchemy.orm import Mapped, mapped_column

from db.base import Base


class UserFood(Base):
    """用户食材表."""

    __tablename__ = "user_food"
    __table_args__ = {"comment": "用户食材表"}

    user_food_id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True, comment="用户食材唯一标识"
    )
    food_id: Mapped[int] = mapped_column(
        Integer, nullable=False, comment="关联预设食材 ID"
    )
    num: Mapped[float] = mapped_column(
        DECIMAL(10, 1), nullable=False, comment="剩余用量"
    )
    unit: Mapped[int] = mapped_column(
        SmallInteger, nullable=False, default=1, comment="单位：1=g, 2=ml, 3=个"
    )
    save_type: Mapped[int] = mapped_column(
        SmallInteger, nullable=False, default=1, comment="保存方式：1=冷藏, 2=冷冻, 3=常温"
    )
    buy_date: Mapped[datetime] = mapped_column(
        DATE, nullable=False, comment="购买日期"
    )
    expire_date: Mapped[datetime] = mapped_column(
        DATE, nullable=False, comment="保鲜截止日期"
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
