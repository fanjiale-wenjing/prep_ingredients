"""用户业务逻辑服务."""

import logging
from datetime import datetime

from enums import UserRole
from schemas.request.user import UserCreateRequest, UserUpdateRequest
from schemas.response.user import UserListResponse, UserResponse
from utils.exceptions import BusinessException, NotFoundException

logger = logging.getLogger(__name__)


class UserService:
    """用户业务服务类，处理用户相关的核心业务逻辑."""

    _users: dict[int, dict] = {}
    _id_counter: int = 0

    @classmethod
    def _next_id(cls) -> int:
        """生成下一个用户ID.

        Returns:
            int: 递增的用户ID
        """
        cls._id_counter += 1
        return cls._id_counter

    @classmethod
    def create_user(cls, request: UserCreateRequest) -> UserResponse:
        """创建新用户.

        Args:
            request: 用户创建请求数据

        Returns:
            UserResponse: 创建成功的用户详情

        Raises:
            BusinessException: 用户名已存在时抛出
        """
        for user in cls._users.values():
            if user["username"] == request.username:
                logger.warning(f"Username already exists: {request.username}")
                raise BusinessException(f"用户名已存在: {request.username}")

        user_id = cls._next_id()
        user_data = {
            "id": user_id,
            "username": request.username,
            "email": request.email,
            "role": request.role.value,
            "created_at": datetime.now(),
        }
        cls._users[user_id] = user_data
        logger.info(f"User created: id={user_id}, username={request.username}")
        return UserResponse(**user_data)

    @classmethod
    def get_user(cls, user_id: int) -> UserResponse:
        """根据ID获取用户详情.

        Args:
            user_id: 用户唯一标识

        Returns:
            UserResponse: 用户详情

        Raises:
            NotFoundException: 用户不存在时抛出
        """
        user = cls._users.get(user_id)
        if not user:
            logger.warning(f"User not found: id={user_id}")
            raise NotFoundException(f"用户不存在: id={user_id}")
        return UserResponse(**user)

    @classmethod
    def list_users(cls, page: int = 1, page_size: int = 10) -> UserListResponse:
        """查询用户列表，支持分页.

        Args:
            page: 页码
            page_size: 每页数量

        Returns:
            UserListResponse: 分页用户列表
        """
        items = list(cls._users.values())
        total = len(items)
        start = (page - 1) * page_size
        end = start + page_size
        page_items = items[start:end]

        return UserListResponse(
            total=total,
            page=page,
            page_size=page_size,
            items=[UserResponse(**u) for u in page_items],
        )

    @classmethod
    def update_user(cls, user_id: int, request: UserUpdateRequest) -> UserResponse:
        """更新用户信息.

        Args:
            user_id: 用户唯一标识
            request: 更新请求数据

        Returns:
            UserResponse: 更新后的用户详情

        Raises:
            NotFoundException: 用户不存在时抛出
        """
        user = cls._users.get(user_id)
        if not user:
            logger.warning(f"User not found for update: id={user_id}")
            raise NotFoundException(f"用户不存在: id={user_id}")

        if request.email is not None:
            user["email"] = request.email
        if request.role is not None:
            user["role"] = request.role.value

        logger.info(f"User updated: id={user_id}")
        return UserResponse(**user)

    @classmethod
    def delete_user(cls, user_id: int) -> None:
        """删除用户.

        Args:
            user_id: 用户唯一标识

        Raises:
            NotFoundException: 用户不存在时抛出
        """
        if user_id not in cls._users:
            logger.warning(f"User not found for delete: id={user_id}")
            raise NotFoundException(f"用户不存在: id={user_id}")
        del cls._users[user_id]
        logger.info(f"User deleted: id={user_id}")
