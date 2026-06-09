# 备菜助手数据库设计文档

## 一、设计概述

### 1.1 设计原则
- **单用户设计**：当前版本不引入用户表，所有数据视为同一用户
- **物理删除**：不实现软删除，直接物理删除数据
- **用量精度**：DECIMAL(10,1) 支持一位小数（如 0.5 个鸡蛋）
- **时间戳策略**：仅核心业务表（recipe, user_food）添加 created_at / updated_at
- **字符集**：UTF-8 (utf8mb4)，支持 Emoji 存储

### 1.2 数据库选型
- **数据库**：MySQL 8.0+
- **存储引擎**：InnoDB
- **字符集**：utf8mb4_unicode_ci

## 二、ER 图说明

```
+----------------+       +------------------+       +----------------+
|     food       |       |     recipe       |       |  recipe_food   |
|  预设食材表     |<------|    用户菜谱表     |------>| 菜谱-食材关联表 |
+----------------+       +------------------+       +----------------+
       |                         |                          |
       |                         |                          |
       |                  +-------------+                   |
       |                  | recipe_step |                   |
       |                  |  菜谱步骤表  |                   |
       |                  +-------------+                   |
       |                                                    |
       |                         +------------------+       |
       |                         |      plan        |       |
       +------------------------>|    准备清单表     |<------+
                                 +------------------+
                                          |
                                          |
                                 +------------------+
                                 |    user_food     |
                                 |   用户食材表      |
                                 +------------------+
```

### 关系说明
- **food → recipe_food ← recipe**：多对多关系，通过 recipe_food 关联表实现
- **recipe → recipe_step**：一对多关系，一个菜谱包含多个步骤
- **recipe → plan**：一对多关系，一个菜谱可被多次加入准备清单
- **food → user_food**：一对多关系，一种预设食材可对应多个用户食材记录

## 三、表结构定义

### 3.1 预设食材表（food）

存储系统预设的标准食材信息，包含名称、Emoji、保鲜天数等。

| 字段名 | 数据类型 | 约束 | 说明 |
|:---|:---|:---|:---|
| food_id | INT UNSIGNED | PRIMARY KEY, AUTO_INCREMENT | 食材唯一标识 |
| food_name | VARCHAR(50) | NOT NULL, UNIQUE | 食材名称 |
| food_emoji | VARCHAR(16) | NOT NULL | 食材对应表情图标 |
| cold_days | TINYINT UNSIGNED | NOT NULL, DEFAULT 0 | 冷藏保鲜天数 |
| freeze_days | TINYINT UNSIGNED | NOT NULL, DEFAULT 0 | 冷冻保鲜天数 |
| normal_days | TINYINT UNSIGNED | NOT NULL, DEFAULT 0 | 常温保鲜天数 |
| default_save_type | TINYINT | NOT NULL, DEFAULT 1 | 默认保存方式：1=冷藏, 2=冷冻, 3=常温 |

**索引：**
- PRIMARY KEY (food_id)
- UNIQUE KEY uk_food_name (food_name)

### 3.2 用户菜谱表（recipe）

存储用户创建或系统预设的菜谱信息。

| 字段名 | 数据类型 | 约束 | 说明 |
|:---|:---|:---|:---|
| recipe_id | INT UNSIGNED | PRIMARY KEY, AUTO_INCREMENT | 菜谱唯一标识 |
| recipe_name | VARCHAR(100) | NOT NULL | 菜名 |
| category | TINYINT | NOT NULL, DEFAULT 1 | 分类：1=家常菜, 2=快手菜, 3=汤品, 4=凉菜, 5=主食 |
| difficulty | TINYINT | NOT NULL, DEFAULT 1 | 难度：1=简单, 2=中等, 3=困难 |
| cook_time | VARCHAR(20) | NOT NULL | 烹饪时长（如"30分钟"） |
| source_type | TINYINT | NOT NULL, DEFAULT 1 | 来源：1=预设, 2=自建 |
| recipe_img_url | VARCHAR(500) | NULL | 菜谱图片 URL |
| created_at | DATETIME | NOT NULL, DEFAULT CURRENT_TIMESTAMP | 创建时间 |
| updated_at | DATETIME | NOT NULL, DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP | 更新时间 |

**索引：**
- PRIMARY KEY (recipe_id)
- KEY idx_category (category)
- KEY idx_source_type (source_type)
- FULLTEXT KEY ft_recipe_name (recipe_name)

### 3.3 菜谱-食材关联表（recipe_food）

存储菜谱与食材的关联关系及用量信息。

| 字段名 | 数据类型 | 约束 | 说明 |
|:---|:---|:---|:---|
| rel_id | INT UNSIGNED | PRIMARY KEY, AUTO_INCREMENT | 关联唯一标识 |
| recipe_id | INT UNSIGNED | NOT NULL, FOREIGN KEY | 关联菜谱 ID |
| food_id | INT UNSIGNED | NOT NULL, FOREIGN KEY | 关联食材 ID |
| num | DECIMAL(10,1) | NOT NULL | 食材用量 |
| unit | TINYINT | NOT NULL, DEFAULT 1 | 单位：1=g, 2=ml, 3=个 |

**索引：**
- PRIMARY KEY (rel_id)
- UNIQUE KEY uk_recipe_food (recipe_id, food_id)
- KEY idx_food_id (food_id)

### 3.4 菜谱步骤表（recipe_step）

存储菜谱的烹饪步骤信息。

| 字段名 | 数据类型 | 约束 | 说明 |
|:---|:---|:---|:---|
| step_id | INT UNSIGNED | PRIMARY KEY, AUTO_INCREMENT | 步骤唯一标识 |
| recipe_id | INT UNSIGNED | NOT NULL, FOREIGN KEY | 关联菜谱 ID |
| step_sort | TINYINT UNSIGNED | NOT NULL | 步骤排序号 |
| step_content | TEXT | NOT NULL | 步骤内容 |

**索引：**
- PRIMARY KEY (step_id)
- UNIQUE KEY uk_recipe_sort (recipe_id, step_sort)
- KEY idx_recipe_id (recipe_id)

### 3.5 准备清单表（plan）

存储用户已选菜品及制作计划信息。

| 字段名 | 数据类型 | 约束 | 说明 |
|:---|:---|:---|:---|
| plan_id | INT UNSIGNED | PRIMARY KEY, AUTO_INCREMENT | 计划唯一标识 |
| recipe_id | INT UNSIGNED | NOT NULL, FOREIGN KEY | 关联菜谱 ID |
| cook_date | DATE | NOT NULL | 制作日期 |
| meal_type | TINYINT | NOT NULL, DEFAULT 1 | 餐次：1=早饭, 2=午饭, 3=晚饭 |
| create_time | DATETIME | NOT NULL, DEFAULT CURRENT_TIMESTAMP | 加入清单时间 |

**索引：**
- PRIMARY KEY (plan_id)
- KEY idx_cook_date (cook_date)
- KEY idx_meal_type (meal_type)
- KEY idx_recipe_id (recipe_id)

### 3.6 用户食材表（user_food）

存储用户已采购的食材信息及保鲜管理。

| 字段名 | 数据类型 | 约束 | 说明 |
|:---|:---|:---|:---|
| user_food_id | INT UNSIGNED | PRIMARY KEY, AUTO_INCREMENT | 用户食材唯一标识 |
| food_id | INT UNSIGNED | NOT NULL, FOREIGN KEY | 关联预设食材 ID |
| num | DECIMAL(10,1) | NOT NULL | 剩余用量 |
| unit | TINYINT | NOT NULL, DEFAULT 1 | 单位：1=g, 2=ml, 3=个 |
| save_type | TINYINT | NOT NULL, DEFAULT 1 | 保存方式：1=冷藏, 2=冷冻, 3=常温 |
| buy_date | DATE | NOT NULL | 购买日期 |
| expire_date | DATE | NOT NULL | 保鲜截止日期 |
| created_at | DATETIME | NOT NULL, DEFAULT CURRENT_TIMESTAMP | 创建时间 |
| updated_at | DATETIME | NOT NULL, DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP | 更新时间 |

**索引：**
- PRIMARY KEY (user_food_id)
- KEY idx_food_id (food_id)
- KEY idx_save_type (save_type)
- KEY idx_expire_date (expire_date)
- KEY idx_buy_date (buy_date)

## 四、数据字典

### 4.1 枚举值定义

| 枚举字段 | 值 | 含义 |
|:---|:---|:---|
| default_save_type / save_type | 1 | 冷藏 |
| | 2 | 冷冻 |
| | 3 | 常温 |
| category | 1 | 家常菜 |
| | 2 | 快手菜 |
| | 3 | 汤品 |
| | 4 | 凉菜 |
| | 5 | 主食 |
| difficulty | 1 | 简单 |
| | 2 | 中等 |
| | 3 | 困难 |
| source_type | 1 | 预设 |
| | 2 | 自建 |
| unit | 1 | g |
| | 2 | ml |
| | 3 | 个 |
| meal_type | 1 | 早饭 |
| | 2 | 午饭 |
| | 3 | 晚饭 |

### 4.2 字段命名规范

- 表名：小写，单数形式
- 主键：{table}_id
- 外键：引用表名_id
- 时间戳：created_at / updated_at
- 布尔/枚举：使用 TINYINT，1-based 枚举值

## 五、性能优化

### 5.1 索引设计
- 所有外键字段建立索引，加速 JOIN 查询
- 高频查询字段建立索引（category, cook_date, expire_date, save_type）
- 菜谱名称使用 FULLTEXT 索引，支持模糊搜索

### 5.2 查询优化
- 临期提醒查询：`expire_date <= CURDATE() + INTERVAL 2 DAY`
- 采购清单汇总：使用 GROUP BY + SUM 合并同食材用量
- 计划分组：按 cook_date + meal_type 排序

## 六、扩展性考虑

### 6.1 未来可扩展项
- 增加用户表：所有业务表添加 user_id 字段即可支持多用户
- 软删除：添加 deleted_at 字段 + 查询条件过滤
- 食材分类：food 表增加 category_id 字段
- 菜谱评分：recipe 表增加 rating / review_count 字段
- 采购历史：新增 purchase_history 表记录采购记录

### 6.2 数据量预估
- 预设食材：预计 200-500 条
- 用户菜谱：预计 50-200 条
- 菜谱步骤：预计 200-1000 条
- 准备清单：预计 10-50 条（短期数据）
- 用户食材：预计 20-100 条
