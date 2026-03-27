"""
数据填充脚本
插入测试数据
"""

import sys
import os
import random
from datetime import datetime, timedelta

# 添加项目根目录到路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from api.database import SessionLocal, engine, Base
from api import crud

def get_period_by_hour(hour: int) -> str:
    """根据小时获取时段"""
    if 7 <= hour < 9:
        return "morning_peak"
    elif 11 <= hour < 14:
        return "noon"
    elif 17 <= hour < 19:
        return "evening_peak"
    else:
        return "other"

def seed_stations(db):
    """填充站点数据"""
    print("正在填充站点数据...")
    
    stations_data = [
        {"name": "合肥南站", "line": "1号线/4号线/5号线", "location": "包河区"},
        {"name": "合肥西站", "line": "3号线", "location": "蜀山区"},
        {"name": "大东门站", "line": "1号线/2号线", "location": "瑶海区"},
        {"name": "三里庵站", "line": "2号线", "location": "蜀山区"},
        {"name": "包公园站", "line": "1号线", "location": "包河区"},
        {"name": "合肥站", "line": "1号线/3号线", "location": "瑶海区"},
        {"name": "天鹅湖站", "line": "3号线/4号线", "location": "政务区"},
        {"name": "五里墩站", "line": "2号线", "location": "蜀山区"},
    ]
    
    for station_data in stations_data:
        existing = crud.get_station_by_name(db, station_data["name"])
        if not existing:
            crud.create_station(
                db,
                name=station_data["name"],
                line=station_data["line"],
                location=station_data["location"]
            )
            print(f"  创建站点: {station_data['name']}")
        else:
            print(f"  站点已存在: {station_data['name']}")
    
    print(f"站点数据填充完成，共 {len(stations_data)} 个站点\n")

def seed_products(db):
    """填充商品数据"""
    print("正在填充商品数据...")
    
    products_data = [
        # 饮料类
        {"name": "矿泉水", "category": "饮料类", "unit_price": 3.0, "stock": 500, "min_stock": 50},
        {"name": "可乐", "category": "饮料类", "unit_price": 5.0, "stock": 300, "min_stock": 30},
        {"name": "咖啡", "category": "饮料类", "unit_price": 12.0, "stock": 200, "min_stock": 20},
        {"name": "果汁", "category": "饮料类", "unit_price": 8.0, "stock": 250, "min_stock": 25},
        
        # 食品类
        {"name": "面包", "category": "食品类", "unit_price": 8.0, "stock": 150, "min_stock": 15},
        {"name": "饼干", "category": "食品类", "unit_price": 6.0, "stock": 200, "min_stock": 20},
        {"name": "零食礼包", "category": "食品类", "unit_price": 25.0, "stock": 100, "min_stock": 10},
        {"name": "三明治", "category": "食品类", "unit_price": 15.0, "stock": 80, "min_stock": 10},
        
        # 电子类
        {"name": "充电宝", "category": "电子类", "unit_price": 89.0, "stock": 50, "min_stock": 5},
        {"name": "数据线", "category": "电子类", "unit_price": 25.0, "stock": 100, "min_stock": 10},
        {"name": "耳机", "category": "电子类", "unit_price": 129.0, "stock": 30, "min_stock": 5},
        
        # 日用品类
        {"name": "雨伞", "category": "日用品类", "unit_price": 35.0, "stock": 60, "min_stock": 10},
        {"name": "纸巾", "category": "日用品类", "unit_price": 3.0, "stock": 400, "min_stock": 40},
        {"name": "口罩", "category": "日用品类", "unit_price": 2.0, "stock": 500, "min_stock": 50},
    ]
    
    for product_data in products_data:
        existing = crud.get_product_by_name(db, product_data["name"])
        if not existing:
            crud.create_product(
                db,
                name=product_data["name"],
                category=product_data["category"],
                unit_price=product_data["unit_price"],
                stock=product_data["stock"],
                min_stock=product_data["min_stock"]
            )
            print(f"  创建商品: {product_data['name']}")
        else:
            print(f"  商品已存在: {product_data['name']}")
    
    print(f"商品数据填充完成，共 {len(products_data)} 个商品\n")

def seed_passenger_records(db):
    """填充客流记录数据"""
    print("正在填充客流记录数据...")
    
    stations = crud.get_stations(db)
    today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    yesterday = today - timedelta(days=1)
    
    total_records = 0
    
    # 为每个站点生成昨日和今日的客流数据
    for station in stations:
        # 基础客流量（根据站点大小设置）
        base_passengers = random.randint(5000, 15000)
        
        # 生成昨日数据
        for hour in range(24):
            record_time = yesterday + timedelta(hours=hour)
            period = get_period_by_hour(hour)
            
            # 根据时段调整客流量
            if period == "morning_peak":
                passenger_count = int(base_passengers * 0.15 * random.uniform(0.8, 1.2))
            elif period == "evening_peak":
                passenger_count = int(base_passengers * 0.18 * random.uniform(0.8, 1.2))
            elif period == "noon":
                passenger_count = int(base_passengers * 0.08 * random.uniform(0.8, 1.2))
            else:
                passenger_count = int(base_passengers * 0.04 * random.uniform(0.8, 1.2))
            
            crud.create_passenger_record(
                db,
                station_id=station.id,
                passenger_count=passenger_count,
                period=period
            )
            total_records += 1
        
        # 生成今日数据（到当前小时）
        current_hour = datetime.now().hour
        for hour in range(current_hour + 1):
            record_time = today + timedelta(hours=hour)
            period = get_period_by_hour(hour)
            
            # 今日客流略有增长
            if period == "morning_peak":
                passenger_count = int(base_passengers * 0.16 * random.uniform(0.8, 1.2))
            elif period == "evening_peak":
                passenger_count = int(base_passengers * 0.19 * random.uniform(0.8, 1.2))
            elif period == "noon":
                passenger_count = int(base_passengers * 0.09 * random.uniform(0.8, 1.2))
            else:
                passenger_count = int(base_passengers * 0.05 * random.uniform(0.8, 1.2))
            
            crud.create_passenger_record(
                db,
                station_id=station.id,
                passenger_count=passenger_count,
                period=period
            )
            total_records += 1
        
        print(f"  站点 {station.name}: 已生成客流记录")
    
    print(f"客流记录填充完成，共 {total_records} 条记录\n")

def seed_sales_records(db):
    """填充销售记录数据"""
    print("正在填充销售记录数据...")
    
    stations = crud.get_stations(db)
    products = crud.get_products(db)
    today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    yesterday = today - timedelta(days=1)
    
    total_records = 0
    
    # 为每个站点生成销售数据
    for station in stations:
        # 根据站点客流确定销售基数
        base_sales = random.randint(100, 300)
        
        # 生成昨日销售数据
        for _ in range(base_sales):
            product = random.choice(products)
            hour = random.randint(6, 23)
            minute = random.randint(0, 59)
            second = random.randint(0, 59)
            sale_time = yesterday + timedelta(hours=hour, minutes=minute, seconds=second)
            
            quantity = random.randint(1, 3)
            
            crud.create_sales_record(
                db,
                station_id=station.id,
                product_id=product.id,
                quantity=quantity,
                unit_price=product.unit_price
            )
            total_records += 1
        
        # 生成今日销售数据（到当前时间）
        current_hour = datetime.now().hour
        current_minute = datetime.now().minute
        
        today_sales_count = int(base_sales * (current_hour + 1) / 24)
        
        for _ in range(today_sales_count):
            product = random.choice(products)
            hour = random.randint(0, min(current_hour, 23))
            minute = random.randint(0, 59) if hour < current_hour else random.randint(0, current_minute)
            second = random.randint(0, 59)
            sale_time = today + timedelta(hours=hour, minutes=minute, seconds=second)
            
            quantity = random.randint(1, 3)
            
            crud.create_sales_record(
                db,
                station_id=station.id,
                product_id=product.id,
                quantity=quantity,
                unit_price=product.unit_price
            )
            total_records += 1
        
        print(f"  站点 {station.name}: 已生成销售记录")
    
    print(f"销售记录填充完成，共 {total_records} 条记录\n")

def seed_inventory_records(db):
    """填充库存记录数据"""
    print("正在填充库存记录数据...")
    
    stations = crud.get_stations(db)
    products = crud.get_products(db)
    
    total_records = 0
    
    # 为每个站点初始化库存
    for station in stations:
        for product in products:
            # 随机初始库存
            quantity = random.randint(20, 100)
            
            crud.create_inventory_record(
                db,
                station_id=station.id,
                product_id=product.id,
                quantity=quantity,
                note="初始库存"
            )
            total_records += 1
        
        print(f"  站点 {station.name}: 已初始化库存")
    
    print(f"库存记录填充完成，共 {total_records} 条记录\n")

def main():
    """主函数"""
    print("=" * 50)
    print("数据填充脚本")
    print("=" * 50 + "\n")
    
    db = SessionLocal()
    try:
        # 填充数据
        seed_stations(db)
        seed_products(db)
        seed_passenger_records(db)
        seed_sales_records(db)
        seed_inventory_records(db)
        
        print("=" * 50)
        print("所有数据填充完成！")
        print("=" * 50)
        
    except Exception as e:
        print(f"\n错误: {e}")
        import traceback
        traceback.print_exc()
    finally:
        db.close()

if __name__ == "__main__":
    main()
