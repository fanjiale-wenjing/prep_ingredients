"""保存方式枚举."""

from enum import Enum


class SaveTypeEnum(Enum):
    """保存方式枚举."""

    COLD = 1
    FREEZE = 2
    NORMAL = 3

    @classmethod
    def get_label(cls, value: int) -> str:
        """获取保存方式标签."""
        _labels = {
            1: "冷藏",
            2: "冷冻",
            3: "常温",
        }
        return _labels.get(value, "未知")

    @classmethod
    def get_days_field(cls, value: int) -> str:
        """获取对应保鲜天数字段名."""
        _fields = {
            1: "cold_days",
            2: "freeze_days",
            3: "normal_days",
        }
        return _fields.get(value, "cold_days")
