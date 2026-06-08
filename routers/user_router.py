"""用户路由模块，处理用户相关的HTTP请求."""

from fastapi import APIRouter, Path, Query

from schemas.request.user import UserCreateRequest, UserUpdateRequest
from schemas.response.base import BaseResponse
from schemas.response.user import UserListResponse, UserResponse
from services.user_service import UserService

router = APIRouter(prefix="/users", tags=["用户管理"])


@router.post(
    "",
    response_model=BaseResponse[UserResponse],
    summary="创建用户",
    description="创建一个新用户",
)
async def create_user(request: UserCreateRequest) -> BaseResponse[UserResponse]:
    """创建用户接口.

    Args:
        request: 用户创建请求数据

    Returns:
        BaseResponse: 包含创建成功的用户详情
    """
    result = UserService.create_user(request)
    return BaseResponse.success(data=result, msg="用户创建成功")


@router.get(
    "/{user_id}",
    response_model=BaseResponse[UserResponse],
    summary="获取用户详情",
    description="根据用户ID获取用户详细信息",
)
async def get_user(
    user_id: int = Path(..., ge=1, description="用户ID"),
) -> BaseResponse[UserResponse]:
    """获取用户详情接口.

    Args:
        user_id: 用户唯一标识

    Returns:
        BaseResponse: 包含用户详情
    """
    result = UserService.get_user(user_id)
    return BaseResponse.success(data=result)


@router.get(
    "",
    response_model=BaseResponse[UserListResponse],
    summary="查询用户列表",
    description="分页查询用户列表",
)
async def list_users(
    page: int = Query(1, ge=1, description="页码"),
    page_size: int = Query(10, ge=1, le=100, description="每页数量"),
) -> BaseResponse[UserListResponse]:
    """查询用户列表接口.

    Args:
        page: 页码
        page_size: 每页数量

    Returns:
        BaseResponse: 包含分页用户列表
    """
    result = UserService.list_users(page=page, page_size=page_size)
    return BaseResponse.success(data=result)


@router.put(
    "/{user_id}",
    response_model=BaseResponse[UserResponse],
    summary="更新用户",
    description="根据用户ID更新用户信息",
)
async def update_user(
    request: UserUpdateRequest,
    user_id: int = Path(..., ge=1, description="用户ID"),
) -> BaseResponse[UserResponse]:
    """更新用户接口.

    Args:
        request: 用户更新请求数据
        user_id: 用户唯一标识

    Returns:
        BaseResponse: 包含更新后的用户详情
    """
    result = UserService.update_user(user_id, request)
    return BaseResponse.success(data=result, msg="用户更新成功")


@router.delete(
    "/{user_id}",
    response_model=BaseResponse[None],
    summary="删除用户",
    description="根据用户ID删除用户",
)
async def delete_user(
    user_id: int = Path(..., ge=1, description="用户ID"),
) -> BaseResponse[None]:
    """删除用户接口.

    Args:
        user_id: 用户唯一标识

    Returns:
        BaseResponse: 删除成功响应
    """
    UserService.delete_user(user_id)
    return BaseResponse.success(msg="用户删除成功")
