"""
综合分析路由
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime, timedelta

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


def generate_recommendations(db: Session) -> List[dict]:
    """生成智能运营建议"""
    recommendations = []
    
    # 1. 高峰期补货建议
    peak_hours = crud.get_peak_hours_distribution(db)
    morning_peak = next((p for p in peak_hours if p['period'] == 'morning_peak'), None)
    evening_peak = next((p for p in peak_hours if p['period'] == 'evening_peak'), None)
    
    if morning_peak and morning_peak['percentage'] > 30:
        recommendations.append({
            "type": "restock",
            "title": "早高峰补货建议",
            "content": f"早高峰客流量占比达 {morning_peak['percentage']}%，建议在6:30前完成饮料、早餐类商品补货。",
            "priority": "high"
        })
    
    if evening_peak and evening_peak['percentage'] > 30:
        recommendations.append({
            "type": "restock",
            "title": "晚高峰补货建议",
            "content": f"晚高峰客流量占比达 {evening_peak['percentage']}%，建议在16:30前完成零食、饮料类商品补货。",
            "priority": "high"
        })
    
    # 2. 销售优化建议
    top_products = crud.get_top_products_by_sales(db, 5)
    if top_products:
        top_product = top_products[0]
        recommendations.append({
            "type": "sales",
            "title": "热销商品推广",
            "content": f"{top_product['product_name']} 今日销量领先，建议在其他站点增加该商品陈列。",
            "priority": "medium"
        })
    
    # 3. 库存管理建议
    low_stock = crud.get_low_stock_alerts(db)
    if low_stock:
        product_names = [item['product_name'] for item in low_stock[:3]]
        recommendations.append({
            "type": "inventory",
            "title": "库存预警",
            "content": f"以下商品库存不足：{', '.join(product_names)}，请及时补货。",
            "priority": "high"
        })
    
    # 4. 站点运营建议
    top_stations = crud.get_top_stations_by_passengers(db, 3)
    if len(top_stations) >= 2:
        busiest = top_stations[0]
        recommendations.append({
            "type": "operations",
            "title": "人员配置优化",
            "content": f"{busiest['station_name']} 客流量最大，建议增加该站点服务人员配置。",
            "priority": "medium"
        })
    
    # 5. 时段分析建议
    noon_data = next((p for p in peak_hours if p['period'] == 'noon'), None)
    if noon_data and noon_data['percentage'] < 15:
        recommendations.append({
            "type": "sales",
            "title": "午间促销建议",
            "content": "午间客流量较低，建议推出午餐套餐优惠或限时折扣活动。",
            "priority": "low"
        })
    
    # 6. 商品类别建议
    category_sales = crud.get_category_sales_distribution(db)
    if len(category_sales) >= 2:
        sorted_categories = sorted(category_sales, key=lambda x: x['sales_amount'], reverse=True)
        top_category = sorted_categories[0]
        bottom_category = sorted_categories[-1]
        
        if top_category['percentage'] > 50:
            recommendations.append({
                "type": "sales",
                "title": "商品结构优化",
                "content": f"{top_category['category']} 销售占比过高，建议丰富 {bottom_category['category']} 类商品种类。",
                "priority": "medium"
            })
    
    # 7. 应急建议
    current_hour = datetime.now().hour
    if current_hour >= 22 or current_hour < 6:
        recommendations.append({
            "type": "emergency",
            "title": "夜间运营提醒",
            "content": "当前处于夜间时段，请确保应急物资充足，关注末班车时段客流。",
            "priority": "low"
        })
    
    # 8. 数据对比建议
    today_passengers = crud.get_today_passenger_count(db)
    yesterday_passengers = crud.get_yesterday_passenger_count(db)
    
    if yesterday_passengers > 0:
        growth = (today_passengers - yesterday_passengers) / yesterday_passengers * 100
        if growth > 20:
            recommendations.append({
                "type": "operations",
                "title": "客流激增预警",
                "content": f"今日客流较昨日增长 {growth:.1f}%，请做好大客流应对准备。",
                "priority": "high"
            })
        elif growth < -20:
            recommendations.append({
                "type": "sales",
                "title": "客流下降分析",
                "content": f"今日客流较昨日下降 {abs(growth):.1f}%，建议分析原因并推出促销活动。",
                "priority": "medium"
            })
    
    return recommendations


@router.get("/analysis/overview", response_model=schemas.ResponseBase)
async def get_overview(db: Session = Depends(get_db)):
    """获取数据概览"""
    today_passengers = crud.get_today_passenger_count(db)
    today_sales = crud.get_today_sales_amount(db)
    yesterday_passengers = crud.get_yesterday_passenger_count(db)
    yesterday_sales = crud.get_yesterday_sales_amount(db)
    active_stations = len(crud.get_active_stations(db))
    products_sold = crud.get_today_products_sold(db)
    
    # 计算增长率
    passenger_growth = 0.0
    if yesterday_passengers > 0:
        passenger_growth = round((today_passengers - yesterday_passengers) / yesterday_passengers * 100, 2)
    
    sales_growth = 0.0
    if yesterday_sales > 0:
        sales_growth = round((today_sales - yesterday_sales) / yesterday_sales * 100, 2)
    
    return {
        "code": 200,
        "message": "success",
        "data": {
            "today_passengers": today_passengers,
            "today_sales": round(today_sales, 2),
            "active_stations": active_stations,
            "total_products_sold": products_sold,
            "yesterday_passengers": yesterday_passengers,
            "yesterday_sales": round(yesterday_sales, 2),
            "passenger_growth": passenger_growth,
            "sales_growth": sales_growth
        }
    }


@router.get("/analysis/recommendations", response_model=schemas.ResponseBase)
async def get_recommendations(db: Session = Depends(get_db)):
    """获取自动化运营建议"""
    recommendations = generate_recommendations(db)
    
    return {
        "code": 200,
        "message": "success",
        "data": {
            "total": len(recommendations),
            "high_priority": len([r for r in recommendations if r['priority'] == 'high']),
            "medium_priority": len([r for r in recommendations if r['priority'] == 'medium']),
            "low_priority": len([r for r in recommendations if r['priority'] == 'low']),
            "recommendations": recommendations
        }
    }


@router.get("/analysis/full", response_model=schemas.ResponseBase)
async def get_full_analysis(db: Session = Depends(get_db)):
    """获取完整分析报告"""
    # 概览数据
    overview_data = {
        "today_passengers": crud.get_today_passenger_count(db),
        "today_sales": round(crud.get_today_sales_amount(db), 2),
        "active_stations": len(crud.get_active_stations(db)),
        "total_products_sold": crud.get_today_products_sold(db),
        "yesterday_passengers": crud.get_yesterday_passenger_count(db),
        "yesterday_sales": round(crud.get_yesterday_sales_amount(db), 2),
        "passenger_growth": 0.0,
        "sales_growth": 0.0
    }
    
    if overview_data["yesterday_passengers"] > 0:
        overview_data["passenger_growth"] = round(
            (overview_data["today_passengers"] - overview_data["yesterday_passengers"]) / 
            overview_data["yesterday_passengers"] * 100, 2
        )
    
    if overview_data["yesterday_sales"] > 0:
        overview_data["sales_growth"] = round(
            (overview_data["today_sales"] - overview_data["yesterday_sales"]) / 
            overview_data["yesterday_sales"] * 100, 2
        )
    
    # 客流分析
    passenger_analysis = {
        "peak_hours": crud.get_peak_hours_distribution(db),
        "top_stations": crud.get_top_stations_by_passengers(db, 5)
    }
    
    # 销售分析
    sales_analysis = {
        "trend": crud.get_sales_trend_by_hour(db),
        "categories": crud.get_category_sales_distribution(db),
        "top_products": crud.get_top_products_by_sales(db, 5)
    }
    
    # 运营建议
    recommendations = generate_recommendations(db)
    
    return {
        "code": 200,
        "message": "success",
        "data": {
            "overview": overview_data,
            "passenger_analysis": passenger_analysis,
            "sales_analysis": sales_analysis,
            "recommendations": recommendations,
            "generated_at": datetime.now().isoformat()
        }
    }


@router.get("/analysis/low-stock", response_model=schemas.ResponseBase)
async def get_low_stock_alerts(db: Session = Depends(get_db)):
    """获取低库存预警"""
    alerts = crud.get_low_stock_alerts(db)
    
    return {
        "code": 200,
        "message": "success",
        "data": {
            "total_alerts": len(alerts),
            "alerts": alerts
        }
    }
