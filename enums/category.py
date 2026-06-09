"""菜谱分类枚举."""

from enum import Enum


class CategoryEnum(Enum):
    """菜谱分类枚举."""

    HOME_STYLE = 1
    QUICK = 2
    SOUP = 3
    COLD_DISH = 4
    STAPLE = 5

    @classmethod
    def get_label(cls, value: int) -> str:
        """获取分类标签."""
        _labels = {
            1: "家常菜",
            2: "快手菜",
            3: "汤品",
            4: "凉菜",
            5: "主食",
        }
        return _labels.get(value, "未知")
