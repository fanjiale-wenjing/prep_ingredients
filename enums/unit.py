"""单位枚举."""

from enum import Enum


class UnitEnum(Enum):
    """单位枚举."""

    GRAM = 1
    MILLILITER = 2
    PIECE = 3

    @classmethod
    def get_label(cls, value: int) -> str:
        """获取单位标签."""
        _labels = {
            1: "g",
            2: "ml",
            3: "个",
        }
        return _labels.get(value, "未知")
