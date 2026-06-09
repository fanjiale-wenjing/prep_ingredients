-- ============================================================
-- 备菜助手数据库建表脚本
-- 数据库: prep_ingredients
-- 字符集: utf8mb4
-- 存储引擎: InnoDB
-- ============================================================

-- 创建数据库（如不存在）
CREATE DATABASE IF NOT EXISTS prep_ingredients
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

USE prep_ingredients;

-- ============================================================
-- 1. 预设食材表 (food)
-- 存储系统预设的标准食材信息
-- ============================================================
DROP TABLE IF EXISTS food;

CREATE TABLE food (
    food_id             INT UNSIGNED        PRIMARY KEY AUTO_INCREMENT COMMENT '食材唯一标识',
    food_name           VARCHAR(50)         NOT NULL COMMENT '食材名称',
    food_emoji          VARCHAR(16)         NOT NULL COMMENT '食材对应表情图标',
    cold_days           TINYINT UNSIGNED    NOT NULL DEFAULT 0 COMMENT '冷藏保鲜天数',
    freeze_days         TINYINT UNSIGNED    NOT NULL DEFAULT 0 COMMENT '冷冻保鲜天数',
    normal_days         TINYINT UNSIGNED    NOT NULL DEFAULT 0 COMMENT '常温保鲜天数',
    default_save_type   TINYINT             NOT NULL DEFAULT 1 COMMENT '默认保存方式：1=冷藏, 2=冷冻, 3=常温',

    UNIQUE KEY uk_food_name (food_name),
    KEY idx_default_save_type (default_save_type)

) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
  COMMENT='预设食材表';


-- ============================================================
-- 2. 用户菜谱表 (recipe)
-- 存储用户创建或系统预设的菜谱信息
-- ============================================================
DROP TABLE IF EXISTS recipe;

CREATE TABLE recipe (
    recipe_id           INT UNSIGNED        PRIMARY KEY AUTO_INCREMENT COMMENT '菜谱唯一标识',
    recipe_name         VARCHAR(100)        NOT NULL COMMENT '菜名',
    category            TINYINT             NOT NULL DEFAULT 1 COMMENT '分类：1=家常菜, 2=快手菜, 3=汤品, 4=凉菜, 5=主食',
    difficulty          TINYINT             NOT NULL DEFAULT 1 COMMENT '难度：1=简单, 2=中等, 3=困难',
    cook_time           VARCHAR(20)         NOT NULL COMMENT '烹饪时长（如"30分钟"）',
    source_type         TINYINT             NOT NULL DEFAULT 1 COMMENT '来源：1=预设, 2=自建',
    recipe_img_url      VARCHAR(500)        NULL COMMENT '菜谱图片 URL',
    created_at          DATETIME            NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at          DATETIME            NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',

    KEY idx_category (category),
    KEY idx_source_type (source_type),
    KEY idx_recipe_name (recipe_name),
    FULLTEXT KEY ft_recipe_name (recipe_name)

) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
  COMMENT='用户菜谱表';


-- ============================================================
-- 3. 菜谱-食材关联表 (recipe_food)
-- 存储菜谱与食材的关联关系及用量信息
-- ============================================================
DROP TABLE IF EXISTS recipe_food;

CREATE TABLE recipe_food (
    rel_id              INT UNSIGNED        PRIMARY KEY AUTO_INCREMENT COMMENT '关联唯一标识',
    recipe_id           INT UNSIGNED        NOT NULL COMMENT '关联菜谱 ID',
    food_id             INT UNSIGNED        NOT NULL COMMENT '关联食材 ID',
    num                 DECIMAL(10,1)       NOT NULL COMMENT '食材用量',
    unit                TINYINT             NOT NULL DEFAULT 1 COMMENT '单位：1=g, 2=ml, 3=个',

    UNIQUE KEY uk_recipe_food (recipe_id, food_id),
    KEY idx_recipe_id (recipe_id),
    KEY idx_food_id (food_id),

    CONSTRAINT fk_recipe_food_recipe
        FOREIGN KEY (recipe_id) REFERENCES recipe(recipe_id)
        ON DELETE CASCADE ON UPDATE CASCADE,
    CONSTRAINT fk_recipe_food_food
        FOREIGN KEY (food_id) REFERENCES food(food_id)
        ON DELETE RESTRICT ON UPDATE CASCADE

) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
  COMMENT='菜谱-食材关联表';


-- ============================================================
-- 4. 菜谱步骤表 (recipe_step)
-- 存储菜谱的烹饪步骤信息
-- ============================================================
DROP TABLE IF EXISTS recipe_step;

CREATE TABLE recipe_step (
    step_id             INT UNSIGNED        PRIMARY KEY AUTO_INCREMENT COMMENT '步骤唯一标识',
    recipe_id           INT UNSIGNED        NOT NULL COMMENT '关联菜谱 ID',
    step_sort           TINYINT UNSIGNED    NOT NULL COMMENT '步骤排序号',
    step_content        TEXT                NOT NULL COMMENT '步骤内容',

    UNIQUE KEY uk_recipe_sort (recipe_id, step_sort),
    KEY idx_recipe_id (recipe_id),

    CONSTRAINT fk_step_recipe
        FOREIGN KEY (recipe_id) REFERENCES recipe(recipe_id)
        ON DELETE CASCADE ON UPDATE CASCADE

) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
  COMMENT='菜谱步骤表';


-- ============================================================
-- 5. 准备清单表 (plan)
-- 存储用户已选菜品及制作计划信息
-- ============================================================
DROP TABLE IF EXISTS plan;

CREATE TABLE plan (
    plan_id             INT UNSIGNED        PRIMARY KEY AUTO_INCREMENT COMMENT '计划唯一标识',
    recipe_id           INT UNSIGNED        NOT NULL COMMENT '关联菜谱 ID',
    cook_date           DATE                NOT NULL COMMENT '制作日期',
    meal_type           TINYINT             NOT NULL DEFAULT 1 COMMENT '餐次：1=早饭, 2=午饭, 3=晚饭',
    create_time         DATETIME            NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '加入清单时间',

    KEY idx_cook_date (cook_date),
    KEY idx_meal_type (meal_type),
    KEY idx_recipe_id (recipe_id),

    CONSTRAINT fk_plan_recipe
        FOREIGN KEY (recipe_id) REFERENCES recipe(recipe_id)
        ON DELETE CASCADE ON UPDATE CASCADE

) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
  COMMENT='准备清单表';


-- ============================================================
-- 6. 用户食材表 (user_food)
-- 存储用户已采购的食材信息及保鲜管理
-- ============================================================
DROP TABLE IF EXISTS user_food;

CREATE TABLE user_food (
    user_food_id        INT UNSIGNED        PRIMARY KEY AUTO_INCREMENT COMMENT '用户食材唯一标识',
    food_id             INT UNSIGNED        NOT NULL COMMENT '关联预设食材 ID',
    num                 DECIMAL(10,1)       NOT NULL COMMENT '剩余用量',
    unit                TINYINT             NOT NULL DEFAULT 1 COMMENT '单位：1=g, 2=ml, 3=个',
    save_type           TINYINT             NOT NULL DEFAULT 1 COMMENT '保存方式：1=冷藏, 2=冷冻, 3=常温',
    buy_date            DATE                NOT NULL COMMENT '购买日期',
    expire_date         DATE                NOT NULL COMMENT '保鲜截止日期',
    created_at          DATETIME            NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at          DATETIME            NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',

    KEY idx_food_id (food_id),
    KEY idx_save_type (save_type),
    KEY idx_expire_date (expire_date),
    KEY idx_buy_date (buy_date),

    CONSTRAINT fk_user_food_food
        FOREIGN KEY (food_id) REFERENCES food(food_id)
        ON DELETE RESTRICT ON UPDATE CASCADE

) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
  COMMENT='用户食材表';
