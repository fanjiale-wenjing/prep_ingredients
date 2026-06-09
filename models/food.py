"""预设食材 ORM 模型."""

from sqlalchemy import Integer, SmallInteger, String
from sqlalchemy.orm import Mapped, mapped_column

from db.base import Base


class Food(Base):
    """预设食材表."""

    __tablename__ = "food"
    __table_args__ = {"comment": "预设食材表"}

    food_id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True, comment="食材唯一标识"
    )
    food_name: Mapped[str] = mapped_column(
        String(50), nullable=False, unique=True, comment="食材名称"
    )
    food_emoji: Mapped[str] = mapped_column(
        String(16), nullable=False, comment="食材对应表情图标"
    )
    cold_days: Mapped[int] = mapped_column(
        SmallInteger, nullable=False, default=0, comment="冷藏保鲜天数"
    )
    freeze_days: Mapped[int] = mapped_column(
        SmallInteger, nullable=False, default=0, comment="冷冻保鲜天数"
    )
    normal_days: Mapped[int] = mapped_column(
        SmallInteger, nullable=False, default=0, comment="常温保鲜天数"
    )
    default_save_type: Mapped[int] = mapped_column(
        SmallInteger, nullable=False, default=1, comment="默认保存方式：1=冷藏, 2=冷冻, 3=常温"
    )
