"""路由层模块."""

from routers.food_router import router as food_router
from routers.home_router import router as home_router
from routers.plan_router import router as plan_router
from routers.recipe_router import router as recipe_router
from routers.user_food_router import router as user_food_router

__all__ = [
    "food_router",
    "home_router",
    "plan_router",
    "recipe_router",
    "user_food_router",
]
