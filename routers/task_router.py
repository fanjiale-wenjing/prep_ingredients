"""任务路由模块，处理任务相关的HTTP请求."""

from fastapi import APIRouter, Path, Query

from schemas.request.task import TaskCreateRequest, TaskQueryRequest, TaskUpdateRequest
from schemas.response.base import BaseResponse
from schemas.response.task import TaskListResponse, TaskResponse
from services.task_service import TaskService

router = APIRouter(prefix="/tasks", tags=["任务管理"])


@router.post(
    "",
    response_model=BaseResponse[TaskResponse],
    summary="创建任务",
    description="创建一个新的任务",
)
async def create_task(request: TaskCreateRequest) -> BaseResponse[TaskResponse]:
    """创建任务接口.

    Args:
        request: 任务创建请求数据

    Returns:
        BaseResponse: 包含创建成功的任务详情
    """
    result = TaskService.create_task(request)
    return BaseResponse.success(data=result, msg="任务创建成功")


@router.get(
    "/{task_id}",
    response_model=BaseResponse[TaskResponse],
    summary="获取任务详情",
    description="根据任务ID获取任务详细信息",
)
async def get_task(
    task_id: int = Path(..., ge=1, description="任务ID"),
) -> BaseResponse[TaskResponse]:
    """获取任务详情接口.

    Args:
        task_id: 任务唯一标识

    Returns:
        BaseResponse: 包含任务详情
    """
    result = TaskService.get_task(task_id)
    return BaseResponse.success(data=result)


@router.get(
    "",
    response_model=BaseResponse[TaskListResponse],
    summary="查询任务列表",
    description="分页查询任务列表，支持状态筛选和关键词搜索",
)
async def list_tasks(
    page: int = Query(1, ge=1, description="页码"),
    page_size: int = Query(10, ge=1, le=100, description="每页数量"),
    status: str = Query(None, description="任务状态筛选"),
    keyword: str = Query(None, description="关键词搜索"),
) -> BaseResponse[TaskListResponse]:
    """查询任务列表接口.

    Args:
        page: 页码
        page_size: 每页数量
        status: 任务状态筛选
        keyword: 关键词搜索

    Returns:
        BaseResponse: 包含分页任务列表
    """
    from enums import TaskStatus

    query = TaskQueryRequest(
        page=page,
        page_size=page_size,
        status=TaskStatus(status) if status else None,
        keyword=keyword,
    )
    result = TaskService.list_tasks(query)
    return BaseResponse.success(data=result)


@router.put(
    "/{task_id}",
    response_model=BaseResponse[TaskResponse],
    summary="更新任务",
    description="根据任务ID更新任务信息",
)
async def update_task(
    request: TaskUpdateRequest,
    task_id: int = Path(..., ge=1, description="任务ID"),
) -> BaseResponse[TaskResponse]:
    """更新任务接口.

    Args:
        request: 任务更新请求数据
        task_id: 任务唯一标识

    Returns:
        BaseResponse: 包含更新后的任务详情
    """
    result = TaskService.update_task(task_id, request)
    return BaseResponse.success(data=result, msg="任务更新成功")


@router.delete(
    "/{task_id}",
    response_model=BaseResponse[None],
    summary="删除任务",
    description="根据任务ID删除任务",
)
async def delete_task(
    task_id: int = Path(..., ge=1, description="任务ID"),
) -> BaseResponse[None]:
    """删除任务接口.

    Args:
        task_id: 任务唯一标识

    Returns:
        BaseResponse: 删除成功响应
    """
    TaskService.delete_task(task_id)
    return BaseResponse.success(msg="任务删除成功")
