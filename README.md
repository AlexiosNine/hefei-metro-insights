# 合肥地铁站点业务数据洞察平台

## 项目简介

这是一个实时展示合肥市区各个地铁站点的客流分析和销售数据的可视化平台，帮助管理者做出数据驱动的决策。

## 功能特性

### 📊 核心数据展示
- **今日总客流**: 实时统计所有地铁站点的客流量
- **今日销售额**: 展示全站点的销售业绩
- **活跃站点数**: 当前运营的地铁站点数量
- **商品总销量**: 所有商品的销售数量

### 🚇 客流分析模块
- **站点客流排行**: 各地铁站点的客流量对比分析
- **TOP 5 站点**: 客流量最高的5个站点及其高峰时段
- **高峰时段分布**: 早高峰、晚高峰、午间及其他时段的客流占比
- **站点高峰时刻**: 每个站点的具体高峰时间段

### 🛍️ 销售数据统计
- **销售趋势**: 全天各个时间段的销售金额变化
- **商品销量排行**: 销量最高的5个商品及其类别和销售峰值时间
- **商品类别占比**: 不同商品类别的销售占比分析

### 🤖 自动化响应建议系统
系统基于数据分析智能生成运营建议，包括：
- **高峰期补货建议**: 提醒提前储备高需求商品
- **销售优化建议**: 基于数据的销售策略优化
- **库存管理建议**: 商品库存的合理配置
- **应急物资建议**: 天气等突发情况的物资准备
- **营运时间优化**: 人员配置和货品供应建议

## 技术栈

### 前端
- **框架**: 原生 HTML5 + CSS3 + JavaScript
- **数据可视化**: Chart.js (图表库)
- **响应式设计**: 自适应各种屏幕尺寸

### 后端
- **框架**: FastAPI (高性能异步 Python Web 框架)
- **数据库**: SQLite (开发环境) / PostgreSQL (生产环境)
- **ORM**: SQLAlchemy
- **API 文档**: 自动生成 Swagger UI 和 ReDoc

## 项目结构

```
Claw/
├── api/                    # 后端 API 代码
│   ├── main.py            # FastAPI 应用入口
│   ├── models.py          # 数据库模型定义
│   ├── schemas.py         # Pydantic 模型（请求/响应）
│   ├── database.py        # 数据库连接配置
│   ├── crud.py            # 数据库 CRUD 操作
│   └── routers/           # API 路由模块
│       ├── stations.py    # 站点相关接口
│       ├── products.py    # 商品相关接口
│       ├── passengers.py  # 客流相关接口
│       └── sales.py       # 销售相关接口
├── docs/                   # 文档目录
│   ├── api.md             # API 接口文档
│   └── deployment.md      # 部署文档
├── scripts/                # 工具脚本
│   ├── init_db.py         # 初始化数据库
│   └── seed_data.py       # 填充测试数据
├── index.html             # 前端页面
├── requirements.txt       # Python 依赖
├── README.md              # 项目说明文档
├── Dockerfile             # Docker 配置
└── docker-compose.yml     # Docker Compose 配置
```

## 快速开始

### 1. 安装依赖

```bash
# 创建虚拟环境（推荐）
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate     # Windows

# 安装依赖
pip install -r requirements.txt
```

### 2. 初始化数据库

```bash
# 运行初始化脚本
python scripts/init_db.py

# 填充测试数据
python scripts/seed_data.py
```

### 3. 启动后端服务

```bash
# 开发模式（自动重载）
uvicorn api.main:app --reload --host 0.0.0.0 --port 8000

# 生产模式
uvicorn api.main:app --host 0.0.0.0 --port 8000 --workers 4
```

### 4. 访问应用

- **前端页面**: http://localhost:8000/index.html
- **API 文档**: http://localhost:8000/docs
- **ReDoc 文档**: http://localhost:8000/redoc

## API 接口

### 基础信息

- **Base URL**: `http://localhost:8000`
- **API Version**: `/api/v1`

### 主要接口

#### 站点管理
- `GET /api/v1/stations` - 获取所有站点列表
- `GET /api/v1/stations/{id}` - 获取指定站点详情
- `POST /api/v1/stations` - 创建新站点
- `PUT /api/v1/stations/{id}` - 更新站点信息
- `DELETE /api/v1/stations/{id}` - 删除站点

#### 商品管理
- `GET /api/v1/products` - 获取所有商品列表
- `GET /api/v1/products/{id}` - 获取指定商品详情
- `POST /api/v1/products` - 创建新商品
- `PUT /api/v1/products/{id}` - 更新商品信息
- `DELETE /api/v1/products/{id}` - 删除商品

#### 客流分析
- `GET /api/v1/passengers/today` - 获取今日客流统计
- `GET /api/v1/passengers/stations/{id}` - 获取指定站点客流
- `GET /api/v1/passengers/peak-hours` - 获取高峰时段分析
- `GET /api/v1/passengers/top-stations` - 获取客流 TOP 5 站点

#### 销售分析
- `GET /api/v1/sales/today` - 获取今日销售统计
- `GET /api/v1/sales/trend` - 获取销售趋势数据
- `GET /api/v1/sales/categories` - 获取商品类别占比
- `GET /api/v1/sales/top-products` - 获取销量 TOP 5 商品

#### 综合分析
- `GET /api/v1/analysis/overview` - 获取数据概览
- `GET /api/v1/analysis/recommendations` - 获取自动化建议

详细的 API 文档请访问：http://localhost:8000/docs

## Docker 部署

### 使用 Docker Compose（推荐）

```bash
# 构建并启动所有服务
docker-compose up -d

# 查看日志
docker-compose logs -f

# 停止服务
docker-compose down
```

### 手动 Docker 部署

```bash
# 构建镜像
docker build -t metro-dashboard .

# 运行容器
docker run -d -p 8000:8000 --name metro-dashboard metro-dashboard
```

## 数据说明

### 地铁站点数据
当前系统包含以下合肥地铁站点：
- 合肥南站
- 合肥西站
- 大东门站
- 三里庵站
- 包公园站
- 合肥站
- 天鹅湖站
- 五里墩站

### 商品类别
- **饮料类**: 矿泉水、咖啡
- **食品类**: 面包、零食礼包
- **电子类**: 充电宝、数据线
- **日用品类**: 雨伞、纸巾

### 客流高峰时段
- **早高峰**: 07:00-09:00
- **午间**: 11:00-14:00
- **晚高峰**: 17:00-19:00
- **其他时段**: 其余时间

## 开发指南

### 添加新的 API 接口

1. 在 `api/routers/` 目录下创建或编辑路由文件
2. 在 `api/crud.py` 中添加数据库操作函数
3. 在 `api/schemas.py` 中定义请求/响应模型
4. 在 `api/main.py` 中注册新的路由

### 数据库迁移

```bash
# 如果修改了数据模型，需要重新初始化数据库
rm metro.db
python scripts/init_db.py
python scripts/seed_data.py
```

### 前端开发

前端文件位于项目根目录的 `index.html`。修改后无需重新启动后端服务，直接刷新浏览器即可查看效果。

## 后续优化方向

- [ ] 接入实时数据源（地铁站点官方数据）
- [ ] 增加数据导出功能（Excel、CSV、PDF）
- [ ] 添加多日数据对比分析
- [ ] 实现用户自定义报表
- [ ] 增加预测分析功能（机器学习）
- [ ] 支持多城市数据展示
- [ ] 实现用户权限管理
- [ ] 添加数据可视化大屏模式
- [ ] 支持实时 WebSocket 推送

## 常见问题

### 1. 端口被占用
如果 8000 端口已被占用，可以修改启动命令中的端口号：
```bash
uvicorn api.main:app --port 8001
```

### 2. 数据库文件丢失
如果 `metro.db` 文件被删除，运行以下命令重新创建：
```bash
python scripts/init_db.py
python scripts/seed_data.py
```

### 3. 前端无法访问 API
检查浏览器控制台是否有跨域错误。确保后端服务正在运行，并且前端中的 API 地址配置正确。

## 技术支持

如有问题或建议，请提交 Issue。

## License

MIT License
