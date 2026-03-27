"""
数据库 CRUD 操作
"""

from sqlalchemy.orm import Session
from sqlalchemy import func, and_, desc
from datetime import datetime, timedelta
from typing import List, Optional

from .database import Station, Product, PassengerRecord, SalesRecord, InventoryRecord, SystemConfig


# ==================== 站点 CRUD ====================

def get_station(db: Session, station_id: int) -> Optional[Station]:
    """根据ID获取站点"""
    return db.query(Station).filter(Station.id == station_id).first()


def get_station_by_name(db: Session, name: str) -> Optional[Station]:
    """根据名称获取站点"""
    return db.query(Station).filter(Station.name == name).first()


def get_stations(db: Session, skip: int = 0, limit: int = 100) -> List[Station]:
    """获取站点列表"""
    return db.query(Station).offset(skip).limit(limit).all()


def get_active_stations(db: Session) -> List[Station]:
    """获取活跃站点列表"""
    return db.query(Station).filter(Station.status == 'active').all()


def create_station(db: Session, name: str, line: str = None, location: str = None) -> Station:
    """创建站点"""
    db_station = Station(name=name, line=line, location=location)
    db.add(db_station)
    db.commit()
    db.refresh(db_station)
    return db_station


def update_station(db: Session, station_id: int, **kwargs) -> Optional[Station]:
    """更新站点"""
    db_station = get_station(db, station_id)
    if db_station:
        for key, value in kwargs.items():
            if value is not None:
                setattr(db_station, key, value)
        db.commit()
        db.refresh(db_station)
    return db_station


def delete_station(db: Session, station_id: int) -> bool:
    """删除站点"""
    db_station = get_station(db, station_id)
    if db_station:
        db.delete(db_station)
        db.commit()
        return True
    return False


# ==================== 商品 CRUD ====================

def get_product(db: Session, product_id: int) -> Optional[Product]:
    """根据ID获取商品"""
    return db.query(Product).filter(Product.id == product_id).first()


def get_product_by_name(db: Session, name: str) -> Optional[Product]:
    """根据名称获取商品"""
    return db.query(Product).filter(Product.name == name).first()


def get_products(db: Session, skip: int = 0, limit: int = 100) -> List[Product]:
    """获取商品列表"""
    return db.query(Product).offset(skip).limit(limit).all()


def get_products_by_category(db: Session, category: str) -> List[Product]:
    """根据类别获取商品"""
    return db.query(Product).filter(Product.category == category).all()


def create_product(db: Session, name: str, category: str, unit_price: float = 0.0, 
                   stock: int = 0, min_stock: int = 10) -> Product:
    """创建商品"""
    db_product = Product(name=name, category=category, unit_price=unit_price, 
                         stock=stock, min_stock=min_stock)
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product


def update_product(db: Session, product_id: int, **kwargs) -> Optional[Product]:
    """更新商品"""
    db_product = get_product(db, product_id)
    if db_product:
        for key, value in kwargs.items():
            if value is not None:
                setattr(db_product, key, value)
        db.commit()
        db.refresh(db_product)
    return db_product


def delete_product(db: Session, product_id: int) -> bool:
    """删除商品"""
    db_product = get_product(db, product_id)
    if db_product:
        db.delete(db_product)
        db.commit()
        return True
    return False


# ==================== 客流记录 CRUD ====================

def get_passenger_record(db: Session, record_id: int) -> Optional[PassengerRecord]:
    """根据ID获取客流记录"""
    return db.query(PassengerRecord).filter(PassengerRecord.id == record_id).first()


def get_passenger_records(db: Session, skip: int = 0, limit: int = 100) -> List[PassengerRecord]:
    """获取客流记录列表"""
    return db.query(PassengerRecord).order_by(desc(PassengerRecord.record_time)).offset(skip).limit(limit).all()


def get_passenger_records_by_station(db: Session, station_id: int) -> List[PassengerRecord]:
    """获取指定站点的客流记录"""
    return db.query(PassengerRecord).filter(
        PassengerRecord.station_id == station_id
    ).order_by(desc(PassengerRecord.record_time)).all()


def get_today_passenger_records(db: Session) -> List[PassengerRecord]:
    """获取今日客流记录"""
    today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    return db.query(PassengerRecord).filter(
        PassengerRecord.record_time >= today
    ).all()


def create_passenger_record(db: Session, station_id: int, passenger_count: int, 
                            period: str = None) -> PassengerRecord:
    """创建客流记录"""
    db_record = PassengerRecord(
        station_id=station_id,
        passenger_count=passenger_count,
        period=period
    )
    db.add(db_record)
    db.commit()
    db.refresh(db_record)
    return db_record


def delete_passenger_record(db: Session, record_id: int) -> bool:
    """删除客流记录"""
    db_record = get_passenger_record(db, record_id)
    if db_record:
        db.delete(db_record)
        db.commit()
        return True
    return False


# ==================== 销售记录 CRUD ====================

def get_sales_record(db: Session, record_id: int) -> Optional[SalesRecord]:
    """根据ID获取销售记录"""
    return db.query(SalesRecord).filter(SalesRecord.id == record_id).first()


def get_sales_records(db: Session, skip: int = 0, limit: int = 100) -> List[SalesRecord]:
    """获取销售记录列表"""
    return db.query(SalesRecord).order_by(desc(SalesRecord.sale_time)).offset(skip).limit(limit).all()


def get_sales_records_by_station(db: Session, station_id: int) -> List[SalesRecord]:
    """获取指定站点的销售记录"""
    return db.query(SalesRecord).filter(
        SalesRecord.station_id == station_id
    ).order_by(desc(SalesRecord.sale_time)).all()


def get_sales_records_by_product(db: Session, product_id: int) -> List[SalesRecord]:
    """获取指定商品的销售记录"""
    return db.query(SalesRecord).filter(
        SalesRecord.product_id == product_id
    ).order_by(desc(SalesRecord.sale_time)).all()


def get_today_sales_records(db: Session) -> List[SalesRecord]:
    """获取今日销售记录"""
    today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    return db.query(SalesRecord).filter(
        SalesRecord.sale_time >= today
    ).all()


def create_sales_record(db: Session, station_id: int, product_id: int, 
                        quantity: int, unit_price: float) -> SalesRecord:
    """创建销售记录"""
    total_price = quantity * unit_price
    db_record = SalesRecord(
        station_id=station_id,
        product_id=product_id,
        quantity=quantity,
        unit_price=unit_price,
        total_price=total_price
    )
    db.add(db_record)
    
    # 更新商品库存
    product = get_product(db, product_id)
    if product:
        product.stock -= quantity
    
    db.commit()
    db.refresh(db_record)
    return db_record


def delete_sales_record(db: Session, record_id: int) -> bool:
    """删除销售记录"""
    db_record = get_sales_record(db, record_id)
    if db_record:
        db.delete(db_record)
        db.commit()
        return True
    return False


# ==================== 库存记录 CRUD ====================

def get_inventory_record(db: Session, record_id: int) -> Optional[InventoryRecord]:
    """根据ID获取库存记录"""
    return db.query(InventoryRecord).filter(InventoryRecord.id == record_id).first()


def get_inventory_records_by_station(db: Session, station_id: int) -> List[InventoryRecord]:
    """获取指定站点的库存记录"""
    return db.query(InventoryRecord).filter(
        InventoryRecord.station_id == station_id
    ).order_by(desc(InventoryRecord.record_time)).all()


def get_inventory_records_by_product(db: Session, product_id: int) -> List[InventoryRecord]:
    """获取指定商品的库存记录"""
    return db.query(InventoryRecord).filter(
        InventoryRecord.product_id == product_id
    ).order_by(desc(InventoryRecord.record_time)).all()


def create_inventory_record(db: Session, station_id: int, product_id: int, 
                            quantity: int, note: str = None) -> InventoryRecord:
    """创建库存记录"""
    db_record = InventoryRecord(
        station_id=station_id,
        product_id=product_id,
        quantity=quantity,
        note=note
    )
    db.add(db_record)
    
    # 更新商品库存
    product = get_product(db, product_id)
    if product:
        product.stock += quantity
    
    db.commit()
    db.refresh(db_record)
    return db_record


# ==================== 统计分析函数 ====================

def get_today_passenger_count(db: Session) -> int:
    """获取今日总客流量"""
    today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    result = db.query(func.sum(PassengerRecord.passenger_count)).filter(
        PassengerRecord.record_time >= today
    ).scalar()
    return result or 0


def get_yesterday_passenger_count(db: Session) -> int:
    """获取昨日总客流量"""
    today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    yesterday_start = today - timedelta(days=1)
    result = db.query(func.sum(PassengerRecord.passenger_count)).filter(
        and_(
            PassengerRecord.record_time >= yesterday_start,
            PassengerRecord.record_time < today
        )
    ).scalar()
    return result or 0


def get_today_sales_amount(db: Session) -> float:
    """获取今日销售额"""
    today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    result = db.query(func.sum(SalesRecord.total_price)).filter(
        SalesRecord.sale_time >= today
    ).scalar()
    return result or 0.0


def get_yesterday_sales_amount(db: Session) -> float:
    """获取昨日销售额"""
    today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    yesterday_start = today - timedelta(days=1)
    result = db.query(func.sum(SalesRecord.total_price)).filter(
        and_(
            SalesRecord.sale_time >= yesterday_start,
            SalesRecord.sale_time < today
        )
    ).scalar()
    return result or 0.0


def get_today_products_sold(db: Session) -> int:
    """获取今日商品总销量"""
    today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    result = db.query(func.sum(SalesRecord.quantity)).filter(
        SalesRecord.sale_time >= today
    ).scalar()
    return result or 0


def get_station_passenger_stats(db: Session, station_id: int) -> dict:
    """获取站点客流统计"""
    today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    
    total = db.query(func.sum(PassengerRecord.passenger_count)).filter(
        and_(
            PassengerRecord.station_id == station_id,
            PassengerRecord.record_time >= today
        )
    ).scalar() or 0
    
    morning = db.query(func.sum(PassengerRecord.passenger_count)).filter(
        and_(
            PassengerRecord.station_id == station_id,
            PassengerRecord.record_time >= today,
            PassengerRecord.period == 'morning_peak'
        )
    ).scalar() or 0
    
    evening = db.query(func.sum(PassengerRecord.passenger_count)).filter(
        and_(
            PassengerRecord.station_id == station_id,
            PassengerRecord.record_time >= today,
            PassengerRecord.period == 'evening_peak'
        )
    ).scalar() or 0
    
    noon = db.query(func.sum(PassengerRecord.passenger_count)).filter(
        and_(
            PassengerRecord.station_id == station_id,
            PassengerRecord.record_time >= today,
            PassengerRecord.period == 'noon'
        )
    ).scalar() or 0
    
    other = db.query(func.sum(PassengerRecord.passenger_count)).filter(
        and_(
            PassengerRecord.station_id == station_id,
            PassengerRecord.record_time >= today,
            PassengerRecord.period == 'other'
        )
    ).scalar() or 0
    
    return {
        'total': total,
        'morning_peak': morning,
        'evening_peak': evening,
        'noon': noon,
        'other': other
    }


def get_top_stations_by_passengers(db: Session, limit: int = 5) -> List[dict]:
    """获取客流量TOP站点"""
    today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    
    results = db.query(
        Station.id,
        Station.name,
        Station.line,
        func.sum(PassengerRecord.passenger_count).label('total_passengers')
    ).join(
        PassengerRecord, Station.id == PassengerRecord.station_id
    ).filter(
        PassengerRecord.record_time >= today
    ).group_by(
        Station.id
    ).order_by(
        desc('total_passengers')
    ).limit(limit).all()
    
    return [
        {
            'station_id': r.id,
            'station_name': r.name,
            'line': r.line,
            'total_passengers': r.total_passengers or 0
        }
        for r in results
    ]


def get_peak_hours_distribution(db: Session) -> List[dict]:
    """获取高峰时段分布"""
    today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    
    total = get_today_passenger_count(db)
    if total == 0:
        return []
    
    periods = [
        ('morning_peak', '早高峰 (07:00-09:00)'),
        ('evening_peak', '晚高峰 (17:00-19:00)'),
        ('noon', '午间 (11:00-14:00)'),
        ('other', '其他时段')
    ]
    
    result = []
    for period, name in periods:
        count = db.query(func.sum(PassengerRecord.passenger_count)).filter(
            and_(
                PassengerRecord.record_time >= today,
                PassengerRecord.period == period
            )
        ).scalar() or 0
        
        result.append({
            'period': period,
            'period_name': name,
            'passenger_count': count,
            'percentage': round(count / total * 100, 2) if total > 0 else 0
        })
    
    return result


def get_sales_trend_by_hour(db: Session) -> List[dict]:
    """获取按小时的销售趋势"""
    today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    
    results = []
    for hour in range(24):
        hour_start = today + timedelta(hours=hour)
        hour_end = today + timedelta(hours=hour + 1)
        
        sales_amount = db.query(func.sum(SalesRecord.total_price)).filter(
            and_(
                SalesRecord.sale_time >= hour_start,
                SalesRecord.sale_time < hour_end
            )
        ).scalar() or 0.0
        
        sales_count = db.query(func.sum(SalesRecord.quantity)).filter(
            and_(
                SalesRecord.sale_time >= hour_start,
                SalesRecord.sale_time < hour_end
            )
        ).scalar() or 0
        
        results.append({
            'hour': hour,
            'hour_label': f'{hour:02d}:00',
            'sales_amount': round(sales_amount, 2),
            'sales_count': sales_count
        })
    
    return results


def get_category_sales_distribution(db: Session) -> List[dict]:
    """获取商品类别销售分布"""
    today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    
    total_sales = get_today_sales_amount(db)
    
    results = db.query(
        Product.category,
        func.sum(SalesRecord.total_price).label('sales_amount'),
        func.sum(SalesRecord.quantity).label('sales_count')
    ).join(
        SalesRecord, Product.id == SalesRecord.product_id
    ).filter(
        SalesRecord.sale_time >= today
    ).group_by(
        Product.category
    ).all()
    
    return [
        {
            'category': r.category,
            'sales_amount': round(r.sales_amount or 0, 2),
            'sales_count': r.sales_count or 0,
            'percentage': round((r.sales_amount or 0) / total_sales * 100, 2) if total_sales > 0 else 0
        }
        for r in results
    ]


def get_top_products_by_sales(db: Session, limit: int = 5) -> List[dict]:
    """获取销量TOP商品"""
    today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    
    results = db.query(
        Product.id,
        Product.name,
        Product.category,
        func.sum(SalesRecord.quantity).label('total_quantity'),
        func.sum(SalesRecord.total_price).label('total_sales')
    ).join(
        SalesRecord, Product.id == SalesRecord.product_id
    ).filter(
        SalesRecord.sale_time >= today
    ).group_by(
        Product.id
    ).order_by(
        desc('total_quantity')
    ).limit(limit).all()
    
    return [
        {
            'product_id': r.id,
            'product_name': r.name,
            'category': r.category,
            'total_quantity': r.total_quantity or 0,
            'total_sales': round(r.total_sales or 0, 2)
        }
        for r in results
    ]


def get_low_stock_alerts(db: Session) -> List[dict]:
    """获取低库存预警"""
    results = db.query(
        Station.id.label('station_id'),
        Station.name.label('station_name'),
        Product.id.label('product_id'),
        Product.name.label('product_name'),
        Product.stock,
        Product.min_stock
    ).join(
        InventoryRecord, Station.id == InventoryRecord.station_id
    ).join(
        Product, InventoryRecord.product_id == Product.id
    ).filter(
        Product.stock <= Product.min_stock
    ).distinct().all()
    
    return [
        {
            'station_id': r.station_id,
            'station_name': r.station_name,
            'product_id': r.product_id,
            'product_name': r.product_name,
            'current_stock': r.stock,
            'min_stock': r.min_stock,
            'shortage': r.min_stock - r.stock
        }
        for r in results
    ]
