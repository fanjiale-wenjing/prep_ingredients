"""难度枚举."""

from enum import Enum


class DifficultyEnum(Enum):
    """难度枚举."""

    EASY = 1
    MEDIUM = 2
    HARD = 3

    @classmethod
    def get_label(cls, value: int) -> str:
        """获取难度标签."""
        _labels = {
            1: "简单",
            2: "中等",
            3: "困难",
        }
        return _labels.get(value, "未知")
