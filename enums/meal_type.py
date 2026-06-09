"""餐次枚举."""

from enum import Enum


class MealTypeEnum(Enum):
    """餐次枚举."""

    BREAKFAST = 1
    LUNCH = 2
    DINNER = 3

    @classmethod
    def get_label(cls, value: int) -> str:
        """获取餐次标签."""
        _labels = {
            1: "早饭",
            2: "午饭",
            3: "晚饭",
        }
        return _labels.get(value, "未知")
