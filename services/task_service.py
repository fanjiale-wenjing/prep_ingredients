"""任务业务逻辑服务."""

import logging
from datetime import datetime
from typing import Optional

from enums import TaskStatus
from schemas.request.task import TaskCreateRequest, TaskQueryRequest, TaskUpdateRequest
from schemas.response.task import TaskListResponse, TaskResponse
from utils.exceptions import BusinessException, NotFoundException

logger = logging.getLogger(__name__)


class TaskService:
    """任务业务服务类，处理任务相关的核心业务逻辑."""

    _tasks: dict[int, dict] = {}
    _id_counter: int = 0

    @classmethod
    def _next_id(cls) -> int:
        """生成下一个任务ID.

        Returns:
            int: 递增的任务ID
        """
        cls._id_counter += 1
        return cls._id_counter

    @classmethod
    def create_task(cls, request: TaskCreateRequest) -> TaskResponse:
        """创建新任务.

        Args:
            request: 任务创建请求数据

        Returns:
            TaskResponse: 创建成功的任务详情
        """
        task_id = cls._next_id()
        now = datetime.now()
        task_data = {
            "id": task_id,
            "title": request.title,
            "description": request.description,
            "status": TaskStatus.PENDING.value,
            "created_at": now,
            "updated_at": now,
        }
        cls._tasks[task_id] = task_data
        logger.info(f"Task created: id={task_id}, title={request.title}")
        return TaskResponse(**task_data)

    @classmethod
    def get_task(cls, task_id: int) -> TaskResponse:
        """根据ID获取任务详情.

        Args:
            task_id: 任务唯一标识

        Returns:
            TaskResponse: 任务详情

        Raises:
            NotFoundException: 任务不存在时抛出
        """
        task = cls._tasks.get(task_id)
        if not task:
            logger.warning(f"Task not found: id={task_id}")
            raise NotFoundException(f"任务不存在: id={task_id}")
        return TaskResponse(**task)

    @classmethod
    def list_tasks(cls, query: TaskQueryRequest) -> TaskListResponse:
        """查询任务列表，支持分页和筛选.

        Args:
            query: 查询参数

        Returns:
            TaskListResponse: 分页任务列表
        """
        items = list(cls._tasks.values())

        if query.status:
            items = [t for t in items if t["status"] == query.status.value]

        if query.keyword:
            keyword = query.keyword.lower()
            items = [
                t
                for t in items
                if keyword in t["title"].lower()
                or (t["description"] and keyword in t["description"].lower())
            ]

        total = len(items)
        start = (query.page - 1) * query.page_size
        end = start + query.page_size
        page_items = items[start:end]

        return TaskListResponse(
            total=total,
            page=query.page,
            page_size=query.page_size,
            items=[TaskResponse(**t) for t in page_items],
        )

    @classmethod
    def update_task(cls, task_id: int, request: TaskUpdateRequest) -> TaskResponse:
        """更新任务信息.

        Args:
            task_id: 任务唯一标识
            request: 更新请求数据

        Returns:
            TaskResponse: 更新后的任务详情

        Raises:
            NotFoundException: 任务不存在时抛出
        """
        task = cls._tasks.get(task_id)
        if not task:
            logger.warning(f"Task not found for update: id={task_id}")
            raise NotFoundException(f"任务不存在: id={task_id}")

        if request.title is not None:
            task["title"] = request.title
        if request.description is not None:
            task["description"] = request.description
        if request.status is not None:
            task["status"] = request.status.value

        task["updated_at"] = datetime.now()
        logger.info(f"Task updated: id={task_id}")
        return TaskResponse(**task)

    @classmethod
    def delete_task(cls, task_id: int) -> None:
        """删除任务.

        Args:
            task_id: 任务唯一标识

        Raises:
            NotFoundException: 任务不存在时抛出
        """
        if task_id not in cls._tasks:
            logger.warning(f"Task not found for delete: id={task_id}")
            raise NotFoundException(f"任务不存在: id={task_id}")
        del cls._tasks[task_id]
        logger.info(f"Task deleted: id={task_id}")
