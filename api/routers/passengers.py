"""
客流分析路由
"""

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime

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


@router.get("/passengers/today", response_model=schemas.ResponseBase)
async def get_today_passengers(db: Session = Depends(get_db)):
    """获取今日客流统计"""
    total_passengers = crud.get_today_passenger_count(db)
    yesterday_passengers = crud.get_yesterday_passenger_count(db)
    
    growth = 0.0
    if yesterday_passengers > 0:
        growth = round((total_passengers - yesterday_passengers) / yesterday_passengers * 100, 2)
    
    return {
        "code": 200,
        "message": "success",
        "data": {
            "today_passengers": total_passengers,
            "yesterday_passengers": yesterday_passengers,
            "growth_rate": growth,
            "record_count": len(crud.get_today_passenger_records(db))
        }
    }


@router.get("/passengers/stations/{station_id}", response_model=schemas.ResponseBase)
async def get_station_passengers(station_id: int, db: Session = Depends(get_db)):
    """获取指定站点客流"""
    station = crud.get_station(db, station_id)
    if not station:
        raise HTTPException(status_code=404, detail="站点不存在")
    
    stats = crud.get_station_passenger_stats(db, station_id)
    
    # 确定高峰时段
    peak_period = "other"
    peak_count = stats['other']
    if stats['morning_peak'] > peak_count:
        peak_period = "morning_peak"
        peak_count = stats['morning_peak']
    if stats['evening_peak'] > peak_count:
        peak_period = "evening_peak"
        peak_count = stats['evening_peak']
    if stats['noon'] > peak_count:
        peak_period = "noon"
        peak_count = stats['noon']
    
    period_names = {
        "morning_peak": "早高峰",
        "evening_peak": "晚高峰",
        "noon": "午间",
        "other": "其他时段"
    }
    
    return {
        "code": 200,
        "message": "success",
        "data": {
            "station_id": station_id,
            "station_name": station.name,
            "line": station.line,
            "total_passengers": stats['total'],
            "morning_peak": stats['morning_peak'],
            "evening_peak": stats['evening_peak'],
            "noon": stats['noon'],
            "other": stats['other'],
            "peak_period": period_names.get(peak_period, "其他时段"),
            "peak_count": peak_count
        }
    }


@router.get("/passengers/peak-hours", response_model=schemas.ResponseBase)
async def get_peak_hours(db: Session = Depends(get_db)):
    """获取高峰时段分析"""
    distribution = crud.get_peak_hours_distribution(db)
    return {
        "code": 200,
        "message": "success",
        "data": {
            "total_passengers": crud.get_today_passenger_count(db),
            "distribution": distribution
        }
    }


@router.get("/passengers/top-stations", response_model=schemas.ResponseBase)
async def get_top_stations(
    limit: int = Query(5, ge=1, le=20),
    db: Session = Depends(get_db)
):
    """获取客流 TOP 站点"""
    top_stations = crud.get_top_stations_by_passengers(db, limit)
    
    # 为每个站点添加高峰时段信息
    for station in top_stations:
        stats = crud.get_station_passenger_stats(db, station['station_id'])
        peak_period = "other"
        peak_count = stats['other']
        if stats['morning_peak'] > peak_count:
            peak_period = "早高峰"
            peak_count = stats['morning_peak']
        if stats['evening_peak'] > peak_count:
            peak_period = "晚高峰"
            peak_count = stats['evening_peak']
        if stats['noon'] > peak_count:
            peak_period = "午间"
            peak_count = stats['noon']
        station['peak_hour'] = peak_period
    
    return {
        "code": 200,
        "message": "success",
        "data": {
            "total": len(top_stations),
            "stations": top_stations
        }
    }


@router.post("/passengers", response_model=schemas.ResponseBase)
async def create_passenger_record(
    record: schemas.PassengerRecordCreate,
    db: Session = Depends(get_db)
):
    """创建客流记录"""
    # 验证站点是否存在
    station = crud.get_station(db, record.station_id)
    if not station:
        raise HTTPException(status_code=404, detail="站点不存在")
    
    db_record = crud.create_passenger_record(
        db,
        station_id=record.station_id,
        passenger_count=record.passenger_count,
        period=record.period
    )
    return {
        "code": 200,
        "message": "客流记录创建成功",
        "data": db_record.to_dict()
    }
