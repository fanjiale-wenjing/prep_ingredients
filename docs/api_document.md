# 备菜助手后端接口文档

## 一、接口通用规范

### 1.1 基础信息

| 项目 | 说明 |
|:---|:---|
| 基础路径 | `/api/v1` |
| 协议 | HTTP/1.1 |
| 数据格式 | JSON |
| 字符编码 | UTF-8 |

### 1.2 统一响应结构

所有接口返回统一格式的响应体：

```json
{
  "code": 200,
  "msg": "success",
  "data": {}
}
```

| 字段 | 类型 | 说明 |
|:---|:---|:---|
| code | int | 业务状态码，200 表示成功 |
| msg | string | 响应消息 |
| data | object / array / null | 响应数据，失败时为 null |

### 1.3 HTTP 状态码

| 状态码 | 含义 | 使用场景 |
|:---|:---|:---|
| 200 | 成功 | 请求处理成功 |
| 400 | 参数错误 | 请求参数校验失败 |
| 404 | 资源不存在 | 查询的资源未找到 |
| 422 | 业务错误 | 业务逻辑校验失败（如重复创建） |
| 500 | 系统错误 | 服务器内部异常 |

### 1.4 通用错误响应示例

**参数错误（400）**
```json
{
  "code": 400,
  "msg": "参数校验失败：recipe_name 不能为空",
  "data": null
}
```

**资源不存在（404）**
```json
{
  "code": 404,
  "msg": "菜谱不存在: id=999",
  "data": null
}
```

**业务错误（422）**
```json
{
  "code": 422,
  "msg": "用户名已存在: alice",
  "data": null
}
```

### 1.5 分页规范

列表接口统一使用以下分页参数：

| 参数 | 类型 | 必填 | 默认值 | 说明 |
|:---|:---|:---|:---|:---|
| page | int | 否 | 1 | 页码，从 1 开始 |
| page_size | int | 否 | 10 | 每页数量，最大 100 |

分页响应数据结构：

```json
{
  "code": 200,
  "msg": "success",
  "data": {
    "total": 100,
    "page": 1,
    "page_size": 10,
    "items": []
  }
}
```

### 1.6 枚举值定义

| 枚举 | 值 | 含义 |
|:---|:---|:---|
| **category（分类）** | 1 | 家常菜 |
| | 2 | 快手菜 |
| | 3 | 汤品 |
| | 4 | 凉菜 |
| | 5 | 主食 |
| **difficulty（难度）** | 1 | 简单 |
| | 2 | 中等 |
| | 3 | 困难 |
| **source_type（来源）** | 1 | 预设 |
| | 2 | 自建 |
| **unit（单位）** | 1 | g |
| | 2 | ml |
| | 3 | 个 |
| **save_type（保存方式）** | 1 | 冷藏 |
| | 2 | 冷冻 |
| | 3 | 常温 |
| **meal_type（餐次）** | 1 | 早饭 |
| | 2 | 午饭 |
| | 3 | 晚饭 |

---

## 二、首页接口

### 2.1 获取食谱计划

获取按日期和餐次分组的食谱计划列表。

- **接口路径**：`GET /api/v1/home/plans`
- **请求参数**：无
- **响应数据**：

```json
{
  "code": 200,
  "msg": "success",
  "data": {
    "groups": [
      {
        "date": "2026-06-09",
        "date_label": "今天 06/09",
        "items": [
          {
            "plan_id": 1,
            "recipe_id": 1,
            "recipe_name": "番茄炒蛋",
            "recipe_img_url": "https://example.com/img/tomato-egg.jpg",
            "meal_type": 2,
            "meal_label": "午饭"
          }
        ]
      },
      {
        "date": "2026-06-10",
        "date_label": "明天 06/10",
        "items": [
          {
            "plan_id": 2,
            "recipe_id": 2,
            "recipe_name": "土豆炖牛肉",
            "recipe_img_url": "https://example.com/img/beef-stew.jpg",
            "meal_type": 3,
            "meal_label": "晚饭"
          }
        ]
      }
    ]
  }
}
```

| 字段 | 类型 | 说明 |
|:---|:---|:---|
| groups | array | 按日期分组的数据 |
| groups[].date | string | 日期，格式 YYYY-MM-DD |
| groups[].date_label | string | 展示标签，如"今天 06/09" |
| groups[].items | array | 该日期下的计划列表 |
| items[].plan_id | int | 计划 ID |
| items[].recipe_id | int | 菜谱 ID |
| items[].recipe_name | string | 菜名 |
| items[].recipe_img_url | string | 菜谱图片 URL |
| items[].meal_type | int | 餐次枚举值 |
| items[].meal_label | string | 餐次展示文本 |

---

### 2.2 获取临期食材提醒

获取 2 天内即将过期的食材列表。

- **接口路径**：`GET /api/v1/home/expiring`
- **请求参数**：无
- **响应数据**：

```json
{
  "code": 200,
  "msg": "success",
  "data": {
    "items": [
      {
        "user_food_id": 1,
        "food_name": "番茄",
        "food_emoji": "🍅",
        "num": 500.0,
        "unit": 1,
        "unit_label": "g",
        "save_type": 1,
        "save_type_label": "冷藏",
        "expire_date": "2026-06-11",
        "remain_days": 2,
        "is_urgent": true
      }
    ]
  }
}
```

| 字段 | 类型 | 说明 |
|:---|:---|:---|
| items | array | 临期食材列表 |
| items[].user_food_id | int | 用户食材 ID |
| items[].food_name | string | 食材名称 |
| items[].food_emoji | string | 食材 Emoji |
| items[].num | decimal | 剩余用量 |
| items[].unit | int | 单位枚举值 |
| items[].unit_label | string | 单位展示文本 |
| items[].save_type | int | 保存方式枚举值 |
| items[].save_type_label | string | 保存方式展示文本 |
| items[].expire_date | string | 保鲜截止日期 |
| items[].remain_days | int | 剩余天数 |
| items[].is_urgent | bool | 是否临期（<=2天） |

---

## 三、菜谱接口

### 3.1 获取菜谱列表

支持分类筛选和名称模糊搜索。

- **接口路径**：`GET /api/v1/recipes`
- **请求参数（Query）**：

| 参数 | 类型 | 必填 | 默认值 | 说明 |
|:---|:---|:---|:---|:---|
| category | int | 否 | - | 分类筛选 |
| keyword | string | 否 | - | 菜名模糊搜索关键词 |
| page | int | 否 | 1 | 页码 |
| page_size | int | 否 | 10 | 每页数量 |

- **响应数据**：

```json
{
  "code": 200,
  "msg": "success",
  "data": {
    "total": 50,
    "page": 1,
    "page_size": 10,
    "items": [
      {
        "recipe_id": 1,
        "recipe_name": "番茄炒蛋",
        "category": 1,
        "category_label": "家常菜",
        "difficulty": 1,
        "difficulty_label": "简单",
        "cook_time": "15分钟",
        "source_type": 1,
        "source_type_label": "预设",
        "recipe_img_url": "https://example.com/img/tomato-egg.jpg"
      }
    ]
  }
}
```

---

### 3.2 获取菜谱详情

获取指定菜谱的完整信息，包含食材清单和烹饪步骤。

- **接口路径**：`GET /api/v1/recipes/{recipe_id}`
- **路径参数**：

| 参数 | 类型 | 必填 | 说明 |
|:---|:---|:---|:---|
| recipe_id | int | 是 | 菜谱 ID |

- **响应数据**：

```json
{
  "code": 200,
  "msg": "success",
  "data": {
    "recipe_id": 1,
    "recipe_name": "番茄炒蛋",
    "category": 1,
    "category_label": "家常菜",
    "difficulty": 1,
    "difficulty_label": "简单",
    "cook_time": "15分钟",
    "source_type": 1,
    "source_type_label": "预设",
    "recipe_img_url": "https://example.com/img/tomato-egg.jpg",
    "created_at": "2026-06-08T10:00:00",
    "updated_at": "2026-06-08T10:00:00",
    "foods": [
      {
        "food_id": 1,
        "food_name": "番茄",
        "food_emoji": "🍅",
        "num": 200.0,
        "unit": 1,
        "unit_label": "g"
      },
      {
        "food_id": 2,
        "food_name": "鸡蛋",
        "food_emoji": "🥚",
        "num": 3.0,
        "unit": 3,
        "unit_label": "个"
      }
    ],
    "steps": [
      {
        "step_sort": 1,
        "step_content": "番茄洗净切块，鸡蛋打散备用"
      },
      {
        "step_sort": 2,
        "step_content": "热锅凉油，倒入蛋液炒至凝固盛出"
      },
      {
        "step_sort": 3,
        "step_content": "锅中留底油，放入番茄翻炒出汁"
      },
      {
        "step_sort": 4,
        "step_content": "倒入炒好的鸡蛋，加盐调味翻炒均匀"
      }
    ]
  }
}
```

---

### 3.3 新增自建菜谱

创建用户自定义菜谱，支持上传菜谱图片。

- **接口路径**：`POST /api/v1/recipes`
- **请求体**：

```json
{
  "recipe_name": "红烧排骨",
  "category": 1,
  "difficulty": 2,
  "cook_time": "45分钟",
  "recipe_img_url": "https://example.com/img/pork-ribs.jpg",
  "foods": [
    {
      "food_id": 5,
      "num": 500.0,
      "unit": 1
    },
    {
      "food_id": 6,
      "num": 20.0,
      "unit": 1
    }
  ],
  "steps": [
    {
      "step_sort": 1,
      "step_content": "排骨洗净焯水，捞出沥干"
    },
    {
      "step_sort": 2,
      "step_content": "锅中放油，加入冰糖炒糖色"
    },
    {
      "step_sort": 3,
      "step_content": "放入排骨翻炒上色，加调料炖煮"
    }
  ]
}
```

| 字段 | 类型 | 必填 | 说明 |
|:---|:---|:---|:---|
| recipe_name | string | 是 | 菜名，1-100 字符 |
| category | int | 是 | 分类枚举值 |
| difficulty | int | 是 | 难度枚举值 |
| cook_time | string | 是 | 烹饪时长 |
| recipe_img_url | string | 否 | 菜谱图片 URL，空则使用默认图 |
| foods | array | 是 | 食材清单，至少 1 条 |
| foods[].food_id | int | 是 | 食材 ID |
| foods[].num | decimal | 是 | 用量 |
| foods[].unit | int | 是 | 单位枚举值 |
| steps | array | 是 | 烹饪步骤 |
| steps[].step_sort | int | 是 | 步骤序号 |
| steps[].step_content | string | 是 | 步骤内容 |

- **响应数据**：

```json
{
  "code": 200,
  "msg": "菜谱创建成功",
  "data": {
    "recipe_id": 10
  }
}
```

---

### 3.4 编辑自建菜谱

修改用户自定义菜谱信息，支持更换/删除图片。

- **接口路径**：`PUT /api/v1/recipes/{recipe_id}`
- **路径参数**：

| 参数 | 类型 | 必填 | 说明 |
|:---|:---|:---|:---|
| recipe_id | int | 是 | 菜谱 ID |

- **请求体**：与新增接口结构相同，全量更新
- **业务规则**：
  - 仅 source_type=2（自建）的菜谱可编辑
  - 预设菜谱返回 403 禁止访问
  - 上传新图则替换原有 URL，删除图片则置空字段

- **响应数据**：

```json
{
  "code": 200,
  "msg": "菜谱更新成功",
  "data": {
    "recipe_id": 10
  }
}
```

---

### 3.5 删除自建菜谱

删除用户自定义菜谱，同步删除关联图片资源。

- **接口路径**：`DELETE /api/v1/recipes/{recipe_id}`
- **路径参数**：

| 参数 | 类型 | 必填 | 说明 |
|:---|:---|:---|:---|
| recipe_id | int | 是 | 菜谱 ID |

- **业务规则**：
  - 仅 source_type=2（自建）的菜谱可删除
  - 预设菜谱返回 403 禁止访问
  - 级联删除关联的 recipe_food、recipe_step 数据

- **响应数据**：

```json
{
  "code": 200,
  "msg": "菜谱删除成功",
  "data": null
}
```

---

## 四、图片上传接口

### 4.1 上传菜谱图片

统一接收图片文件，返回可访问 URL。

- **接口路径**：`POST /api/v1/upload/image`
- **请求体**：multipart/form-data

| 字段 | 类型 | 必填 | 说明 |
|:---|:---|:---|:---|
| file | file | 是 | 图片文件，支持 jpg/png/webp |
| biz_type | string | 是 | 业务类型，固定值 "recipe" |

- **响应数据**：

```json
{
  "code": 200,
  "msg": "上传成功",
  "data": {
    "url": "https://example.com/upload/recipe/20260609/abc123.jpg"
  }
}
```

---

## 五、准备清单接口

### 5.1 添加菜品至准备清单

将菜谱加入准备清单，指定制作日期和餐次。

- **接口路径**：`POST /api/v1/plans`
- **请求体**：

```json
{
  "recipe_id": 1,
  "cook_date": "2026-06-09",
  "meal_type": 2
}
```

| 字段 | 类型 | 必填 | 说明 |
|:---|:---|:---|:---|
| recipe_id | int | 是 | 菜谱 ID |
| cook_date | string | 是 | 制作日期，格式 YYYY-MM-DD |
| meal_type | int | 是 | 餐次枚举值 |

- **响应数据**：

```json
{
  "code": 200,
  "msg": "添加成功",
  "data": {
    "plan_id": 5
  }
}
```

---

### 5.2 获取准备清单

获取当前准备清单中的菜品列表及自动汇总的采购清单。

- **接口路径**：`GET /api/v1/plans`
- **请求参数**：无
- **响应数据**：

```json
{
  "code": 200,
  "msg": "success",
  "data": {
    "recipes": [
      {
        "plan_id": 1,
        "recipe_id": 1,
        "recipe_name": "番茄炒蛋",
        "recipe_img_url": "https://example.com/img/tomato-egg.jpg",
        "cook_date": "2026-06-09",
        "meal_type": 2,
        "meal_label": "午饭"
      },
      {
        "plan_id": 2,
        "recipe_id": 2,
        "recipe_name": "土豆炖牛肉",
        "recipe_img_url": "https://example.com/img/beef-stew.jpg",
        "cook_date": "2026-06-10",
        "meal_type": 3,
        "meal_label": "晚饭"
      }
    ],
    "shopping_list": [
      {
        "food_id": 1,
        "food_name": "番茄",
        "food_emoji": "🍅",
        "num": 200.0,
        "unit": 1,
        "unit_label": "g"
      },
      {
        "food_id": 2,
        "food_name": "鸡蛋",
        "food_emoji": "🥚",
        "num": 3.0,
        "unit": 3,
        "unit_label": "个"
      },
      {
        "food_id": 3,
        "food_name": "土豆",
        "food_emoji": "🥔",
        "num": 300.0,
        "unit": 1,
        "unit_label": "g"
      },
      {
        "food_id": 4,
        "food_name": "牛肉",
        "food_emoji": "🥩",
        "num": 250.0,
        "unit": 1,
        "unit_label": "g"
      }
    ]
  }
}
```

| 字段 | 类型 | 说明 |
|:---|:---|:---|
| recipes | array | 已选菜谱列表 |
| recipes[].plan_id | int | 计划 ID |
| recipes[].recipe_id | int | 菜谱 ID |
| recipes[].recipe_name | string | 菜名 |
| recipes[].recipe_img_url | string | 菜谱图片 URL |
| recipes[].cook_date | string | 制作日期 |
| recipes[].meal_type | int | 餐次枚举值 |
| recipes[].meal_label | string | 餐次展示文本 |
| shopping_list | array | 自动汇总的采购清单 |
| shopping_list[].food_id | int | 食材 ID |
| shopping_list[].food_name | string | 食材名称 |
| shopping_list[].food_emoji | string | 食材 Emoji |
| shopping_list[].num | decimal | 总用量（已合并） |
| shopping_list[].unit | int | 单位枚举值 |
| shopping_list[].unit_label | string | 单位展示文本 |

---

### 5.3 移除准备清单菜品

从准备清单中移除指定菜品，同步更新采购清单。

- **接口路径**：`DELETE /api/v1/plans/{plan_id}`
- **路径参数**：

| 参数 | 类型 | 必填 | 说明 |
|:---|:---|:---|:---|
| plan_id | int | 是 | 计划 ID |

- **响应数据**：

```json
{
  "code": 200,
  "msg": "移除成功",
  "data": {
    "shopping_list": []
  }
}
```

---

### 5.4 清空准备清单

清空全部已选菜品和采购清单。

- **接口路径**：`DELETE /api/v1/plans`
- **请求参数**：无
- **响应数据**：

```json
{
  "code": 200,
  "msg": "清空成功",
  "data": null
}
```

---

### 5.5 确认采购完成

完成采购后提交确认，系统自动将食材录入食材库并清空准备清单。

- **接口路径**：`POST /api/v1/plans/confirm`
- **请求体**：

```json
{
  "items": [
    {
      "food_id": 1,
      "num": 200.0,
      "unit": 1,
      "save_type": 1,
      "buy_date": "2026-06-09"
    },
    {
      "food_id": 2,
      "num": 3.0,
      "unit": 3,
      "save_type": 1,
      "buy_date": "2026-06-09"
    }
  ]
}
```

| 字段 | 类型 | 必填 | 说明 |
|:---|:---|:---|:---|
| items | array | 是 | 采购食材列表 |
| items[].food_id | int | 是 | 食材 ID |
| items[].num | decimal | 是 | 用量 |
| items[].unit | int | 是 | 单位枚举值 |
| items[].save_type | int | 是 | 保存方式枚举值 |
| items[].buy_date | string | 是 | 购买日期 |

- **业务逻辑**：
  1. 根据 food_id 查询预设食材保鲜天数
  2. 按 save_type 匹配对应保鲜天数（cold_days / freeze_days / normal_days）
  3. expire_date = buy_date + 保鲜天数
  4. 批量插入 user_food 表
  5. 清空 plan 表全部数据

- **响应数据**：

```json
{
  "code": 200,
  "msg": "采购完成",
  "data": {
    "added_count": 2
  }
}
```

---

## 六、我的食材接口

### 6.1 获取用户食材列表

按保存方式分组展示用户食材，包含保鲜倒计时。

- **接口路径**：`GET /api/v1/user-foods`
- **请求参数（Query）**：

| 参数 | 类型 | 必填 | 默认值 | 说明 |
|:---|:---|:---|:---|:---|
| save_type | int | 否 | - | 按保存方式筛选 |

- **响应数据**：

```json
{
  "code": 200,
  "msg": "success",
  "data": {
    "groups": [
      {
        "save_type": 1,
        "save_type_label": "冷藏",
        "items": [
          {
            "user_food_id": 1,
            "food_id": 1,
            "food_name": "番茄",
            "food_emoji": "🍅",
            "num": 500.0,
            "unit": 1,
            "unit_label": "g",
            "save_type": 1,
            "save_type_label": "冷藏",
            "buy_date": "2026-06-09",
            "expire_date": "2026-06-16",
            "remain_days": 7,
            "is_urgent": false
          }
        ]
      },
      {
        "save_type": 2,
        "save_type_label": "冷冻",
        "items": [
          {
            "user_food_id": 3,
            "food_id": 4,
            "food_name": "牛肉",
            "food_emoji": "🥩",
            "num": 500.0,
            "unit": 1,
            "unit_label": "g",
            "save_type": 2,
            "save_type_label": "冷冻",
            "buy_date": "2026-06-09",
            "expire_date": "2026-12-06",
            "remain_days": 180,
            "is_urgent": false
          }
        ]
      }
    ]
  }
}
```

---

### 6.2 新增用户食材

手动添加食材至食材库，自动计算保鲜截止日期。

- **接口路径**：`POST /api/v1/user-foods`
- **请求体**：

```json
{
  "food_id": 1,
  "num": 500.0,
  "unit": 1,
  "save_type": 1,
  "buy_date": "2026-06-09"
}
```

| 字段 | 类型 | 必填 | 说明 |
|:---|:---|:---|:---|
| food_id | int | 是 | 食材 ID |
| num | decimal | 是 | 用量 |
| unit | int | 是 | 单位枚举值 |
| save_type | int | 是 | 保存方式枚举值 |
| buy_date | string | 是 | 购买日期 |

- **业务逻辑**：
  - 根据 food_id 查询预设食材保鲜天数
  - expire_date = buy_date + 对应 save_type 的保鲜天数

- **响应数据**：

```json
{
  "code": 200,
  "msg": "添加成功",
  "data": {
    "user_food_id": 10,
    "expire_date": "2026-06-16"
  }
}
```

---

### 6.3 编辑用户食材

修改已有食材信息，保存方式/日期变更时重算保鲜截止日期。

- **接口路径**：`PUT /api/v1/user-foods/{user_food_id}`
- **路径参数**：

| 参数 | 类型 | 必填 | 说明 |
|:---|:---|:---|:---|
| user_food_id | int | 是 | 用户食材 ID |

- **请求体**：与新增接口结构相同
- **业务逻辑**：修改 save_type 或 buy_date 时，重新计算 expire_date

- **响应数据**：

```json
{
  "code": 200,
  "msg": "更新成功",
  "data": {
    "user_food_id": 10,
    "expire_date": "2026-12-09"
  }
}
```

---

### 6.4 删除用户食材

删除指定的用户食材。

- **接口路径**：`DELETE /api/v1/user-foods/{user_food_id}`
- **路径参数**：

| 参数 | 类型 | 必填 | 说明 |
|:---|:---|:---|:---|
| user_food_id | int | 是 | 用户食材 ID |

- **响应数据**：

```json
{
  "code": 200,
  "msg": "删除成功",
  "data": null
}
```

---

## 七、预设食材接口

### 7.1 预设食材联想搜索

根据关键词搜索预设食材，供前端输入联想使用。

- **接口路径**：`GET /api/v1/foods/search`
- **请求参数（Query）**：

| 参数 | 类型 | 必填 | 默认值 | 说明 |
|:---|:---|:---|:---|:---|
| keyword | string | 是 | - | 搜索关键词 |
| limit | int | 否 | 10 | 返回数量上限 |

- **响应数据**：

```json
{
  "code": 200,
  "msg": "success",
  "data": {
    "items": [
      {
        "food_id": 1,
        "food_name": "番茄",
        "food_emoji": "🍅",
        "cold_days": 7,
        "freeze_days": 30,
        "normal_days": 3,
        "default_save_type": 1,
        "default_save_type_label": "冷藏"
      }
    ]
  }
}
```

---

## 八、接口依赖关系

```
首页
  ├── GET /api/v1/home/plans
  │     └── 依赖: plan, recipe
  └── GET /api/v1/home/expiring
        └── 依赖: user_food, food

菜谱
  ├── GET /api/v1/recipes
  │     └── 依赖: recipe
  ├── GET /api/v1/recipes/{id}
  │     └── 依赖: recipe, recipe_food, recipe_step, food
  ├── POST /api/v1/recipes
  │     └── 依赖: recipe, recipe_food, recipe_step, food
  ├── PUT /api/v1/recipes/{id}
  │     └── 依赖: recipe, recipe_food, recipe_step, food
  └── DELETE /api/v1/recipes/{id}
        └── 依赖: recipe, recipe_food, recipe_step

图片上传
  └── POST /api/v1/upload/image
        └── 独立，无数据库依赖

准备清单
  ├── POST /api/v1/plans
  │     └── 依赖: plan, recipe
  ├── GET /api/v1/plans
  │     └── 依赖: plan, recipe, recipe_food, food
  ├── DELETE /api/v1/plans/{id}
  │     └── 依赖: plan
  ├── DELETE /api/v1/plans
  │     └── 依赖: plan
  └── POST /api/v1/plans/confirm
        └── 依赖: plan, food, user_food

我的食材
  ├── GET /api/v1/user-foods
  │     └── 依赖: user_food, food
  ├── POST /api/v1/user-foods
  │     └── 依赖: user_food, food
  ├── PUT /api/v1/user-foods/{id}
  │     └── 依赖: user_food, food
  └── DELETE /api/v1/user-foods/{id}
        └── 依赖: user_food

预设食材
  └── GET /api/v1/foods/search
        └── 依赖: food
```

---

## 九、业务逻辑说明

### 9.1 采购清单汇总逻辑

1. 查询 plan 表中全部记录，获取所有 recipe_id
2. 根据 recipe_id 查询 recipe_food 表，获取所有食材及用量
3. 按 food_id + unit 分组，对 num 字段求和
4. 关联 food 表获取食材名称和 Emoji
5. 返回合并后的食材列表

### 9.2 保鲜截止日期计算逻辑

```
expire_date = buy_date + 保鲜天数

保鲜天数根据 save_type 从 food 表获取：
- save_type = 1（冷藏）→ cold_days
- save_type = 2（冷冻）→ freeze_days
- save_type = 3（常温）→ normal_days
```

### 9.3 临期判断逻辑

```
remain_days = DATEDIFF(expire_date, CURDATE())
is_urgent = remain_days <= 2
```

### 9.4 食谱计划分组逻辑

1. 查询 plan 表全部记录
2. 按 cook_date 升序分组
3. 同日期内按 meal_type 升序排序（早饭→午饭→晚饭）
4. cook_date = 今天 时，date_label 显示"今天 MM/DD"
5. cook_date = 明天 时，date_label 显示"明天 MM/DD"
6. 其他日期显示"MM/DD"
