---
alwaysApply: false
description: FastAPI 后端开发规范
---
# FastAPI 后端开发规范

基准：PEP8 标准 \+ 后端通用最佳实践｜适用：FastAPI 全项目｜属性：团队强制

## 1\. 通用代码风格（强制）

- 缩进：固定4空格，禁止Tab

- 行宽：单行≤88字符

- 空格：运算符/逗号后1空格，括号内无多余空格

- 空行：类/函数间隔2行，函数内逻辑块间隔1行，文件末尾保留1空行

- 导入：标准库→第三方库→本地库，分组空行；一行一导入；禁止通配符导入

## 2\. 统一命名规范（强制）

- 变量/函数/方法：小写蛇形

- 类：大驼峰

- 常量：全大写下划线

- 私有属性/方法：单下划线前缀

- 模块/包：短小写蛇形

- 禁止：拼音命名、歧义命名、无意义命名（循环临时变量除外）

## 3\. 通用语法规范（强制）

- 所有函数必须添加完整类型注解（入参\+返回值）

- 优先使用 with 上下文、推导式；代码嵌套≤3层

- 禁用：eval、exec、可变默认参数、裸 except

- 字符串统一使用 f\-string

- 空值判断统一使用 if not x，禁止 x == None

## 4\. 项目结构规范（FastAPI 专属）

### 4\.1 文件通用规则

- 文件命名：小写蛇形，无中文、无特殊字符

- 单文件代码≤500行，严格单一职责

### 4\.2 标准目录结构

```Plain Text
项目根目录/
├── main.py        # 项目入口，初始化FastAPI实例、全局配置
├── config/        # 多环境配置，支持环境变量加载，隔离开发/测试/生产
├── enums/         # 业务枚举、状态码、类型常量（禁止硬编码）
├── routers/       # 路由层，注册接口、分发HTTP请求
├── schemas/       # Pydantic数据模型，请求/响应校验与结构化
├── services/      # 核心业务逻辑、数据处理、数据库操作
├── utils/         # 通用工具、公共方法
├── tests/         # 单元测试
└── requirements.txt # 锁定依赖版本
```

## 5\. 异常与日志规范（强制）

- 异常精准捕获，禁止裸 except，禁止空捕获不处理

- 线上禁用 print，统一使用 logging 分级日志

- 业务异常主动抛自定义异常，禁止静默失败

- 项目必须配置全局异常拦截器

## 6\. 注释规范（精简有效）

- 公共类、公共方法必须携带标准文档字符串（功能、入参、返回值）

- 仅注释复杂逻辑，禁止无效冗余注释

- 不写文件头作者、日期信息，由 Git 管理

## 7\. 工程化规范

- 依赖全部写入 requirements\.txt 锁定版本

- 代码提交前必须经过 black 格式化、flake8 校验

- 核心业务必须编写单元测试

## 8\. FastAPI 分层强制规范

### 8\.1 路由层 routers（纯转发层）

- 按业务模块拆分路由文件，禁止大文件堆砌

- 统一路由 prefix、tags，接口遵循 RESTful 资源命名

- 路由只做：参数接收、参数校验、调用 Service

- 路由禁止书写任何业务、数据库逻辑

- 所有接口使用项目统一响应结构，禁止自定义返回

### 8\.2 模型层 schemas（数据校验唯一层）

- 所有入参、出参强制使用 Pydantic，禁止裸 dict

- 严格区分：Path/Query/Body/Response 四类模型

- 所有字段约束、校验、默认值在模型定义，不写在业务代码

- 所有字段必填 description，通用字段使用基类继承复用

### 8\.3 业务层 services（逻辑唯一层）

- 数据库操作、业务计算、数据组装全部放在 Service

- Service 纯业务无 HTTP 侵入，不接收 Request/Response

- 入参为基础类型/Schema，返回结构化数据

- 禁止向外返回原生 ORM 对象

- 单模块单文件，单方法单职责

### 8\.4 常量与配置（统一收口）

- 所有业务状态、码值、类型枚举统一 enums，禁止硬编码

- 所有环境变量、密钥、超时、业务配置统一 config，禁止硬编码

- 多环境通过环境变量动态切换，代码内无环境硬写

### 8\.5 请求参数规范

- 资源ID/唯一标识 → Path

- 筛选、排序、分页 → Query

- 新增、修改复杂结构体 → Body

- 所有列表接口统一 page / page\_size 分页参数

### 8\.6 统一异常与响应

- 内置三层异常：参数异常、业务异常、系统异常

- 全局统一拦截，不对外暴露原生堆栈信息

- 严格规范 HTTP 状态码：200/4xx/5xx 各司其职

- 所有接口强制返回：code、msg、data 标准结构

### 8\.7 自动文档规范

- 接口必须填写 summary、description

- 复杂接口补充请求响应示例

- 废弃接口标记 deprecated=True，只下线不删除

### 8.8 安全与性能强制约束

- 禁止循环查库、嵌套查询，批量数据统一聚合

- 密码、密钥等敏感数据：不返回、不打日志

- 跨域精细化配置，禁止全局放行

- 耗时接口必须加超时控制，长任务异步处理

## 9. 异步接口开发规范

### 9.1 异步接口实现标准

- **所有路由处理函数必须使用 async def 声明**，禁止在路由层使用同步函数

- **Service 层优先使用 async def**，涉及 I/O 操作（数据库、网络请求、文件读写）的函数必须异步化

- **纯 CPU 计算且无 I/O 的 Service 方法可使用同步 def**，但需在路由层通过 asyncio.to_thread 或 run_in_executor 调用

- **数据库操作必须使用异步 ORM（如 SQLAlchemy async）或异步驱动**，禁止在异步函数中直接使用同步数据库连接

### 9.2 FastAPI 异步特性最佳实践

- **路由层标准写法**：

  ```python
  @router.get("/items", summary="获取列表")
  async def list_items(query: ItemQuery) -> BaseResponse[ItemListResponse]:
      result = await ItemService.list_items(query)
      return BaseResponse.success(data=result)
  ```

- **Service 层异步调用链**：

  ```python
  class ItemService:
      @classmethod
      async def list_items(cls, query: ItemQuery) -> ItemListResponse:
          async with async_session() as session:
              result = await session.execute(select(Item))
              items = result.scalars().all()
              return ItemListResponse(...)
  ```

- **并发查询使用 asyncio.gather**：

  ```python
  recipe, foods, steps = await asyncio.gather(
      RecipeService.get_recipe(recipe_id),
      RecipeService.get_foods(recipe_id),
      RecipeService.get_steps(recipe_id),
  )
  ```

- **后台任务使用 BackgroundTasks**：

  ```python
  async def create_item(request: ItemCreate, background_tasks: BackgroundTasks) -> BaseResponse:
      item = await ItemService.create(request)
      background_tasks.add_task(_send_notification, item.id)
      return BaseResponse.success(data=item)
  ```

### 9.3 异步与同步接口区分标识

- **路由层**：所有接口统一使用 `async def`，不区分标识

- **Service 层**：异步方法命名不加特殊前缀，与同步方法保持一致；纯同步工具方法使用 `_sync` 后缀或放入独立 sync_utils 模块

- **第三方库调用**：同步阻塞库（如 requests、PIL）必须通过 `asyncio.to_thread()` 或 `loop.run_in_executor()` 包装

  ```python
  import asyncio

  def _sync_process_image(image_path: str) -> bytes:
      # PIL 同步处理
      ...

  async def process_image(image_path: str) -> bytes:
      return await asyncio.to_thread(_sync_process_image, image_path)
  ```

### 9.4 异步操作错误处理机制

- **异步异常必须使用 try/except 精准捕获**，禁止裸 except

- **数据库事务异常使用 async with session.begin() 自动管理回滚**

  ```python
  async with async_session() as session:
      async with session.begin():
          session.add(entity)
          # 异常自动回滚
  ```

- **超时控制使用 asyncio.wait_for 或 async_timeout**

  ```python
  try:
      result = await asyncio.wait_for(
          external_api.call(), timeout=5.0
      )
  except asyncio.TimeoutError:
      raise BusinessException("外部服务调用超时")
  ```

- **并发任务异常处理**：使用 `return_exceptions=True` 捕获 gather 中的单个任务异常

  ```python
  results = await asyncio.gather(
      task1(), task2(), task3(),
      return_exceptions=True
  )
  for result in results:
      if isinstance(result, Exception):
          logger.error(f"Task failed: {result}")
  ```

- **全局异步异常拦截**：在 main.py 中配置统一的 async exception_handler

  ```python
  @app.exception_handler(Exception)
  async def global_exception_handler(request: Request, exc: Exception) -> JSONResponse:
      logger.error(f"Unhandled exception: {exc}", exc_info=True)
      return JSONResponse(
          status_code=500,
          content=BaseResponse.error(code=500, msg="系统内部错误").model_dump()
      )
  ```

### 9.5 异步接口性能测试要求

- **所有异步接口必须编写异步单元测试**，使用 pytest-asyncio 插件

  ```python
  import pytest

  @pytest.mark.asyncio
  async def test_list_items():
      result = await ItemService.list_items(ItemQuery(page=1))
      assert result.total >= 0
  ```

- **性能测试关注指标**：

  | 指标 | 要求 |
  |:---|:---|
  | 并发连接数 | 单接口支持 ≥ 100 并发 |
  | 响应时间 P99 | ≤ 500ms（简单查询）/ ≤ 2000ms（复杂聚合） |
  | 吞吐量 | ≥ 500 RPS（纯内存操作）/ ≥ 100 RPS（含数据库） |
  | 协程泄漏 | 零泄漏，使用 `asyncio.all_tasks()` 检测 |

- **压力测试工具**：使用 locust 或 aiohttp 编写异步压测脚本，禁止使用同步压测工具（如 ab、siege）测试异步接口

- **数据库连接池监控**：异步数据库连接池大小需根据并发量配置，推荐 `pool_size=10`, `max_overflow=20`

- **异步阻塞检测**：开发阶段启用 `PYTHONASYNCIODEBUG=1` 检测阻塞调用，CI 流水线集成异步性能基准测试