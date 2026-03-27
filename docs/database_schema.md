# 数据库表结构文档

## 概述

数据库类型：SQLite  
数据库文件：`metro.db`  
ORM框架：SQLAlchemy

---

## 表结构详情

### 1. stations (地铁站表)

存储地铁站点信息

| 字段名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| id | INTEGER | PRIMARY KEY, AUTOINCREMENT | 站点ID |
| name | VARCHAR(50) | UNIQUE, NOT NULL | 站点名称 |
| line | VARCHAR(20) | NULLABLE | 所属线路 |
| location | VARCHAR(100) | NULLABLE | 站点位置 |
| status | VARCHAR(20) | DEFAULT 'active' | 状态：active/maintenance/closed |

**索引**：
- PRIMARY KEY (id)
- UNIQUE INDEX (name)

**关系**：
- 一对多：passenger_records
- 一对多：sales_records
- 一对多：inventory_records

---

### 2. products (商品表)

存储商品信息

| 字段名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| id | INTEGER | PRIMARY KEY, AUTOINCREMENT | 商品ID |
| name | VARCHAR(50) | UNIQUE, NOT NULL | 商品名称 |
| category | VARCHAR(30) | NOT NULL | 类别：饮料类/食品类/电子类/日用品类 |
| unit_price | FLOAT | DEFAULT 0.0 | 单价 |
| stock | INTEGER | DEFAULT 0 | 库存数量 |
| min_stock | INTEGER | DEFAULT 10 | 最低库存阈值 |

**索引**：
- PRIMARY KEY (id)
- UNIQUE INDEX (name)

**关系**：
- 一对多：sales_records
- 一对多：inventory_records

---

### 3. passenger_records (客流记录表)

存储各站点的客流数据

| 字段名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| id | INTEGER | PRIMARY KEY, AUTOINCREMENT | 记录ID |
| station_id | INTEGER | FOREIGN KEY, NOT NULL | 站点ID |
| record_time | DATETIME | DEFAULT CURRENT_TIMESTAMP | 记录时间 |
| passenger_count | INTEGER | DEFAULT 0 | 客流量 |
| period | VARCHAR(20) | NULLABLE | 时段：morning_peak/evening_peak/noon/other |

**索引**：
- PRIMARY KEY (id)
- INDEX (station_id)
- INDEX (record_time)

**外键**：
- station_id -> stations(id)

---

### 4. sales_records (销售记录表)

存储商品销售记录

| 字段名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| id | INTEGER | PRIMARY KEY, AUTOINCREMENT | 记录ID |
| station_id | INTEGER | FOREIGN KEY, NOT NULL | 站点ID |
| product_id | INTEGER | FOREIGN KEY, NOT NULL | 商品ID |
| quantity | INTEGER | DEFAULT 0 | 销售数量 |
| unit_price | FLOAT | DEFAULT 0.0 | 单价 |
| total_price | FLOAT | DEFAULT 0.0 | 总价 |
| sale_time | DATETIME | DEFAULT CURRENT_TIMESTAMP | 销售时间 |

**索引**：
- PRIMARY KEY (id)
- INDEX (station_id)
- INDEX (product_id)
- INDEX (sale_time)

**外键**：
- station_id -> stations(id)
- product_id -> products(id)

---

### 5. inventory_records (库存记录表)

存储各站点商品库存记录

| 字段名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| id | INTEGER | PRIMARY KEY, AUTOINCREMENT | 记录ID |
| station_id | INTEGER | FOREIGN KEY, NOT NULL | 站点ID |
| product_id | INTEGER | FOREIGN KEY, NOT NULL | 商品ID |
| quantity | INTEGER | DEFAULT 0 | 库存数量 |
| record_time | DATETIME | DEFAULT CURRENT_TIMESTAMP | 记录时间 |
| note | VARCHAR(200) | NULLABLE | 备注 |

**索引**：
- PRIMARY KEY (id)
- INDEX (station_id)
- INDEX (product_id)

**外键**：
- station_id -> stations(id)
- product_id -> products(id)

---

### 6. system_configs (系统配置表)

存储系统配置项

| 字段名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| id | INTEGER | PRIMARY KEY, AUTOINCREMENT | 配置ID |
| config_key | VARCHAR(50) | UNIQUE, NOT NULL | 配置键 |
| config_value | VARCHAR(500) | NULLABLE | 配置值 |
| description | VARCHAR(200) | NULLABLE | 描述 |
| updated_at | DATETIME | DEFAULT CURRENT_TIMESTAMP | 更新时间 |

**索引**：
- PRIMARY KEY (id)
- UNIQUE INDEX (config_key)

---

## ER图

```
┌─────────────────┐
│    stations     │
├─────────────────┤
│ PK id           │
│    name         │
│    line         │
│    location     │
│    status       │
└────────┬────────┘
         │
         │ 1:N
         │
    ┌────┴────┐
    │         │
    ▼         ▼
┌───────────────┐  ┌───────────────┐  ┌───────────────┐
│passenger_     │  │  sales_       │  │  inventory_   │
│  records      │  │  records      │  │  records      │
├───────────────┤  ├───────────────┤  ├───────────────┤
│ PK id         │  │ PK id         │  │ PK id         │
│ FK station_id │  │ FK station_id │  │ FK station_id │
│    record_time│  │ FK product_id │  │ FK product_id │
│    passenger_ │  │    quantity   │  │    quantity   │
│      count    │  │    unit_price │  │    record_time│
│    period     │  │    total_price│  │    note       │
└───────────────┘  │    sale_time  │  └───────────────┘
                   └───────┬───────┘
                           │
                           │ N:1
                           │
                   ┌───────┴───────┐
                   │    products   │
                   ├───────────────┤
                   │ PK id         │
                   │    name       │
                   │    category   │
                   │    unit_price │
                   │    stock      │
                   │    min_stock  │
                   └───────────────┘
```

---

## 当前数据量

| 表名 | 记录数 |
|------|--------|
| stations | 8 |
| products | 14 |
| passenger_records | 208 |
| sales_records | 1,816 |
| inventory_records | 112 |
| system_configs | 0 |

---

## 常用查询示例

### 查询今日总客流
```sql
SELECT SUM(passenger_count) 
FROM passenger_records 
WHERE DATE(record_time) = DATE('now');
```

### 查询今日销售额
```sql
SELECT SUM(total_price) 
FROM sales_records 
WHERE DATE(sale_time) = DATE('now');
```

### 查询TOP5站点客流
```sql
SELECT s.name, SUM(p.passenger_count) as total
FROM stations s
JOIN passenger_records p ON s.id = p.station_id
WHERE DATE(p.record_time) = DATE('now')
GROUP BY s.id
ORDER BY total DESC
LIMIT 5;
```

### 查询低库存商品
```sql
SELECT s.name as station, p.name as product, p.stock, p.min_stock
FROM products p
JOIN inventory_records i ON p.id = i.product_id
JOIN stations s ON i.station_id = s.id
WHERE p.stock <= p.min_stock;
```
