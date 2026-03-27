"""
销售分析路由
"""

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from ..database import SessionLocal
from .. import crud, schemas

router = APIRouter()


def get_db():
    """获取数据库会话"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/sales/today", response_model=schemas.ResponseBase)
async def get_today_sales(db: Session = Depends(get_db)):
    """获取今日销售统计"""
    today_sales = crud.get_today_sales_amount(db)
    yesterday_sales = crud.get_yesterday_sales_amount(db)
    products_sold = crud.get_today_products_sold(db)
    
    growth = 0.0
    if yesterday_sales > 0:
        growth = round((today_sales - yesterday_sales) / yesterday_sales * 100, 2)
    
    return {
        "code": 200,
        "message": "success",
        "data": {
            "today_sales": round(today_sales, 2),
            "yesterday_sales": round(yesterday_sales, 2),
            "growth_rate": growth,
            "products_sold": products_sold,
            "record_count": len(crud.get_today_sales_records(db))
        }
    }


@router.get("/sales/trend", response_model=schemas.ResponseBase)
async def get_sales_trend(db: Session = Depends(get_db)):
    """获取销售趋势数据（按小时）"""
    trend = crud.get_sales_trend_by_hour(db)
    return {
        "code": 200,
        "message": "success",
        "data": {
            "trend": trend
        }
    }


@router.get("/sales/categories", response_model=schemas.ResponseBase)
async def get_category_sales(db: Session = Depends(get_db)):
    """获取商品类别占比"""
    categories = crud.get_category_sales_distribution(db)
    return {
        "code": 200,
        "message": "success",
        "data": {
            "total_sales": crud.get_today_sales_amount(db),
            "categories": categories
        }
    }


@router.get("/sales/top-products", response_model=schemas.ResponseBase)
async def get_top_products(
    limit: int = Query(5, ge=1, le=20),
    db: Session = Depends(get_db)
):
    """获取销量 TOP 商品"""
    top_products = crud.get_top_products_by_sales(db, limit)
    
    # 为每个商品添加销售峰值时间
    for product in top_products:
        # 获取该商品的销售记录
        sales_records = crud.get_sales_records_by_product(db, product['product_id'])
        if sales_records:
            # 统计每个小时的销量
            hour_sales = {}
            for record in sales_records:
                hour = record.sale_time.hour
                hour_sales[hour] = hour_sales.get(hour, 0) + record.quantity
            
            # 找出销量最高的时段
            if hour_sales:
                peak_hour = max(hour_sales, key=hour_sales.get)
                product['peak_hour'] = f"{peak_hour:02d}:00"
            else:
                product['peak_hour'] = "--:--"
        else:
            product['peak_hour'] = "--:--"
    
    return {
        "code": 200,
        "message": "success",
        "data": {
            "total": len(top_products),
            "products": top_products
        }
    }


@router.get("/sales/stations/{station_id}", response_model=schemas.ResponseBase)
async def get_station_sales(station_id: int, db: Session = Depends(get_db)):
    """获取指定站点销售记录"""
    station = crud.get_station(db, station_id)
    if not station:
        raise HTTPException(status_code=404, detail="站点不存在")
    
    sales_records = crud.get_sales_records_by_station(db, station_id)
    
    # 计算今日销售额
    today_sales = sum(record.total_price for record in sales_records 
                      if record.sale_time.date() == __import__('datetime').date.today())
    
    return {
        "code": 200,
        "message": "success",
        "data": {
            "station_id": station_id,
            "station_name": station.name,
            "today_sales": round(today_sales, 2),
            "total_records": len(sales_records),
            "sales": [record.to_dict() for record in sales_records]
        }
    }


@router.post("/sales", response_model=schemas.ResponseBase)
async def create_sales_record(
    record: schemas.SalesRecordCreate,
    db: Session = Depends(get_db)
):
    """创建销售记录"""
    # 验证站点是否存在
    station = crud.get_station(db, record.station_id)
    if not station:
        raise HTTPException(status_code=404, detail="站点不存在")
    
    # 验证商品是否存在
    product = crud.get_product(db, record.product_id)
    if not product:
        raise HTTPException(status_code=404, detail="商品不存在")
    
    # 检查库存
    if product.stock < record.quantity:
        raise HTTPException(
            status_code=400, 
            detail=f"库存不足，当前库存: {product.stock}"
        )
    
    db_record = crud.create_sales_record(
        db,
        station_id=record.station_id,
        product_id=record.product_id,
        quantity=record.quantity,
        unit_price=record.unit_price
    )
    return {
        "code": 200,
        "message": "销售记录创建成功",
        "data": db_record.to_dict()
    }
