"""来源枚举."""

from enum import Enum


class SourceTypeEnum(Enum):
    """来源枚举."""

    PRESET = 1
    CUSTOM = 2

    @classmethod
    def get_label(cls, value: int) -> str:
        """获取来源标签."""
        _labels = {
            1: "预设",
            2: "自建",
        }
        return _labels.get(value, "未知")
