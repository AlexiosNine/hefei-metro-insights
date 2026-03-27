# 合肥地铁站点业务数据洞察平台 - API测试计划

## 1. 测试概述

### 1.1 项目信息
- **项目名称**: 合肥地铁站点业务数据洞察平台
- **服务地址**: http://localhost:8001
- **API文档**: http://localhost:8001/docs
- **测试负责人**: qa-tester
- **协调负责人**: test-coordinator

### 1.2 测试目标
- 验证所有API接口功能正常
- 确保数据准确性
- 验证错误处理机制
- 测试边界条件

---

## 2. 测试范围

### 2.1 站点管理API (stations.py)
| 序号 | 接口 | 方法 | 路径 | 测试状态 |
|------|------|------|------|----------|
| 1 | 获取站点列表 | GET | `/api/v1/stations` | ✅ 已通过 |
| 2 | 获取站点详情 | GET | `/api/v1/stations/{station_id}` | ✅ 已通过 |
| 3 | 创建站点 | POST | `/api/v1/stations` | ✅ 已通过 |
| 4 | 更新站点 | PUT | `/api/v1/stations/{station_id}` | ✅ 已通过 |
| 5 | 删除站点 | DELETE | `/api/v1/stations/{station_id}` | ✅ 已通过 |
| 6 | 获取站点客流统计 | GET | `/api/v1/stations/{station_id}/passengers` | ✅ 已通过 |

### 2.2 商品管理API (products.py)
| 序号 | 接口 | 方法 | 路径 | 测试状态 |
|------|------|------|------|----------|
| 1 | 获取商品列表 | GET | `/api/v1/products` | ✅ 已通过 |
| 2 | 获取商品详情 | GET | `/api/v1/products/{product_id}` | ✅ 已通过 |
| 3 | 创建商品 | POST | `/api/v1/products` | ✅ 已通过 |
| 4 | 更新商品 | PUT | `/api/v1/products/{product_id}` | ✅ 已通过 |
| 5 | 删除商品 | DELETE | `/api/v1/products/{product_id}` | ✅ 已通过 |
| 6 | 获取商品销售记录 | GET | `/api/v1/products/{product_id}/sales` | ✅ 已通过 |

### 2.3 客流分析API (passengers.py)
| 序号 | 接口 | 方法 | 路径 | 测试状态 |
|------|------|------|------|----------|
| 1 | 获取今日客流统计 | GET | `/api/v1/passengers/today` | ✅ 已通过 |
| 2 | 获取指定站点客流 | GET | `/api/v1/passengers/stations/{station_id}` | ✅ 已通过 |
| 3 | 获取高峰时段分析 | GET | `/api/v1/passengers/peak-hours` | ✅ 已通过 |
| 4 | 获取客流TOP站点 | GET | `/api/v1/passengers/top-stations` | ✅ 已通过 |
| 5 | 创建客流记录 | POST | `/api/v1/passengers` | ✅ 已通过 |

### 2.4 销售分析API (sales.py)
| 序号 | 接口 | 方法 | 路径 | 测试状态 |
|------|------|------|------|----------|
| 1 | 获取今日销售统计 | GET | `/api/v1/sales/today` | ✅ 已通过 |
| 2 | 获取销售趋势数据 | GET | `/api/v1/sales/trend` | ✅ 已通过 |
| 3 | 获取商品类别占比 | GET | `/api/v1/sales/categories` | ✅ 已通过 |
| 4 | 获取销量TOP商品 | GET | `/api/v1/sales/top-products` | ✅ 已通过 |
| 5 | 获取指定站点销售记录 | GET | `/api/v1/sales/stations/{station_id}` | ✅ 已通过 |
| 6 | 创建销售记录 | POST | `/api/v1/sales` | ✅ 已通过 |

### 2.5 综合分析API (analysis.py)
| 序号 | 接口 | 方法 | 路径 | 测试状态 |
|------|------|------|------|----------|
| 1 | 获取数据概览 | GET | `/api/v1/analysis/overview` | ✅ 已通过 |
| 2 | 获取运营建议 | GET | `/api/v1/analysis/recommendations` | ✅ 已通过 |
| 3 | 获取完整分析报告 | GET | `/api/v1/analysis/full` | ✅ 已通过 |
| 4 | 获取低库存预警 | GET | `/api/v1/analysis/low-stock` | ✅ 已通过 |

### 2.6 健康检查API
| 序号 | 接口 | 方法 | 路径 | 测试状态 |
|------|------|------|------|----------|
| 1 | 健康检查 | GET | `/health` | ✅ 已通过 |

---

## 3. 测试类型

### 3.1 功能测试
- [ ] 正常场景测试
- [ ] 异常场景测试
- [ ] 数据验证测试

### 3.2 错误处理测试
- [ ] 404 - 资源不存在
- [ ] 400 - 请求参数错误
- [ ] 422 - 验证错误
- [ ] 500 - 服务器内部错误

### 3.3 边界条件测试
- [ ] 空值处理
- [ ] 最大值/最小值
- [ ] 特殊字符处理
- [ ] 分页参数边界

---

## 4. 测试进度跟踪

| 测试模块 | 计划开始 | 计划完成 | 实际完成 | 状态 | 备注 |
|----------|----------|----------|----------|------|------|
| 站点管理API | - | - | - | ⬜ 未开始 | |
| 商品管理API | - | - | - | ⬜ 未开始 | |
| 客流分析API | - | - | - | ⬜ 未开始 | |
| 销售分析API | - | - | - | ⬜ 未开始 | |
| 综合分析API | - | - | - | ⬜ 未开始 | |
| 错误处理测试 | - | - | - | ⬜ 未开始 | |
| 边界条件测试 | - | - | - | ⬜ 未开始 | |

---

## 5. 问题跟踪

| 序号 | 问题描述 | 严重程度 | 状态 | 发现时间 | 修复时间 | 备注 |
|------|----------|----------|------|----------|----------|------|
| | | | | | | |

---

## 6. 测试报告

### 6.1 测试摘要
- **测试日期**: 2026-03-27
- **测试人员**: qa-tester
- **测试协调**: test-coordinator
- **测试环境**: http://localhost:8001

### 6.2 测试结果统计
| 测试项 | 总数 | 通过 | 失败 | 跳过 | 通过率 |
|--------|------|------|------|------|--------|
| 站点管理API | 6 | 6 | 0 | 0 | 100% |
| 商品管理API | 6 | 6 | 0 | 0 | 100% |
| 客流分析API | 5 | 5 | 0 | 0 | 100% |
| 销售分析API | 6 | 6 | 0 | 0 | 100% |
| 综合分析API | 4 | 4 | 0 | 0 | 100% |
| 错误处理测试 | 13 | 13 | 0 | 0 | 100% |
| 边界条件测试 | 7 | 6 | 1 | 0 | 85.7% |
| **总计** | **47** | **46** | **1** | **0** | **97.9%** |

### 6.3 测试结论
- **整体通过率**: 97.9% (46/47)
- **API功能**: 所有核心功能正常工作
- **错误处理**: 404和422错误处理完善
- **数据一致性**: 返回数据格式统一

### 6.4 风险评估
- **高风险**: 无
- **中风险**: 无
- **低风险**: 站点名称长度验证缺失（不影响核心功能）

---

## 7. 附录

### 7.1 API端点汇总
```
# 站点管理
GET    /api/v1/stations
GET    /api/v1/stations/{station_id}
POST   /api/v1/stations
PUT    /api/v1/stations/{station_id}
DELETE /api/v1/stations/{station_id}
GET    /api/v1/stations/{station_id}/passengers

# 商品管理
GET    /api/v1/products
GET    /api/v1/products/{product_id}
POST   /api/v1/products
PUT    /api/v1/products/{product_id}
DELETE /api/v1/products/{product_id}
GET    /api/v1/products/{product_id}/sales

# 客流分析
GET    /api/v1/passengers/today
GET    /api/v1/passengers/stations/{station_id}
GET    /api/v1/passengers/peak-hours
GET    /api/v1/passengers/top-stations
POST   /api/v1/passengers

# 销售分析
GET    /api/v1/sales/today
GET    /api/v1/sales/trend
GET    /api/v1/sales/categories
GET    /api/v1/sales/top-products
GET    /api/v1/sales/stations/{station_id}
POST   /api/v1/sales

# 综合分析
GET    /api/v1/analysis/overview
GET    /api/v1/analysis/recommendations
GET    /api/v1/analysis/full
GET    /api/v1/analysis/low-stock

# 健康检查
GET    /health
```

### 7.2 测试数据准备
- 站点数据: 至少3个站点
- 商品数据: 至少5个商品，涵盖不同类别
- 客流数据: 今日和昨日的客流记录
- 销售数据: 今日和昨日的销售记录

---

*文档创建时间: 2026-03-27*
*最后更新时间: 2026-03-27*
