"""
站点管理路由
"""

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List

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


@router.get("/stations", response_model=schemas.ResponseBase)
async def get_stations(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db)
):
    """获取所有站点列表"""
    stations = crud.get_stations(db, skip=skip, limit=limit)
    return {
        "code": 200,
        "message": "success",
        "data": {
            "total": len(stations),
            "stations": [station.to_dict() for station in stations]
        }
    }


@router.get("/stations/{station_id}", response_model=schemas.ResponseBase)
async def get_station(station_id: int, db: Session = Depends(get_db)):
    """获取指定站点详情"""
    station = crud.get_station(db, station_id)
    if not station:
        raise HTTPException(status_code=404, detail="站点不存在")
    return {
        "code": 200,
        "message": "success",
        "data": station.to_dict()
    }


@router.post("/stations", response_model=schemas.ResponseBase)
async def create_station(station: schemas.StationCreate, db: Session = Depends(get_db)):
    """创建新站点"""
    # 检查站点名是否已存在
    existing = crud.get_station_by_name(db, station.name)
    if existing:
        raise HTTPException(status_code=400, detail="站点名称已存在")
    
    db_station = crud.create_station(
        db, 
        name=station.name, 
        line=station.line, 
        location=station.location
    )
    return {
        "code": 200,
        "message": "站点创建成功",
        "data": db_station.to_dict()
    }


@router.put("/stations/{station_id}", response_model=schemas.ResponseBase)
async def update_station(
    station_id: int, 
    station: schemas.StationUpdate, 
    db: Session = Depends(get_db)
):
    """更新站点信息"""
    db_station = crud.get_station(db, station_id)
    if not db_station:
        raise HTTPException(status_code=404, detail="站点不存在")
    
    # 如果更新名称，检查是否与其他站点冲突
    if station.name and station.name != db_station.name:
        existing = crud.get_station_by_name(db, station.name)
        if existing:
            raise HTTPException(status_code=400, detail="站点名称已存在")
    
    updated = crud.update_station(
        db, 
        station_id,
        name=station.name,
        line=station.line,
        location=station.location,
        status=station.status
    )
    return {
        "code": 200,
        "message": "站点更新成功",
        "data": updated.to_dict()
    }


@router.delete("/stations/{station_id}", response_model=schemas.ResponseBase)
async def delete_station(station_id: int, db: Session = Depends(get_db)):
    """删除站点"""
    db_station = crud.get_station(db, station_id)
    if not db_station:
        raise HTTPException(status_code=404, detail="站点不存在")
    
    crud.delete_station(db, station_id)
    return {
        "code": 200,
        "message": "站点删除成功",
        "data": None
    }


@router.get("/stations/{station_id}/passengers", response_model=schemas.ResponseBase)
async def get_station_passengers(station_id: int, db: Session = Depends(get_db)):
    """获取指定站点的客流统计"""
    station = crud.get_station(db, station_id)
    if not station:
        raise HTTPException(status_code=404, detail="站点不存在")
    
    stats = crud.get_station_passenger_stats(db, station_id)
    return {
        "code": 200,
        "message": "success",
        "data": {
            "station_id": station_id,
            "station_name": station.name,
            "total_passengers": stats['total'],
            "morning_peak": stats['morning_peak'],
            "evening_peak": stats['evening_peak'],
            "noon": stats['noon'],
            "other": stats['other']
        }
    }
