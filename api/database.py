"""
地铁站点业务数据洞察平台 - 数据库连接配置
"""

from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime

# 数据库连接配置
DATABASE_URL = "sqlite:///./metro.db"

# 创建数据库引擎
engine = create_engine(
    DATABASE_URL, connect_args={"check_same_thread": False}, echo=False
)

# 创建会话工厂
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 创建基类
Base = declarative_base()


class Station(Base):
    """地铁站模型"""
    __tablename__ = "stations"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), unique=True, index=True, nullable=False)
    line = Column(String(20), nullable=True)  # 地铁线路
    location = Column(String(100), nullable=True)  # 站点位置
    status = Column(String(20), default='active')  # active, maintenance, closed

    # 关系
    passenger_records = relationship("PassengerRecord", back_populates="station")
    sales_records = relationship("SalesRecord", back_populates="station")
    inventory_records = relationship("InventoryRecord", back_populates="station")

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'line': self.line,
            'location': self.location,
            'status': self.status
        }


class Product(Base):
    """商品模型"""
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), unique=True, index=True, nullable=False)
    category = Column(String(30), nullable=False)  # 饮料、食品、电子、日用品
    unit_price = Column(Float, default=0.0)
    stock = Column(Integer, default=0)
    min_stock = Column(Integer, default=10)  # 最低库存阈值

    # 关系
    sales_records = relationship("SalesRecord", back_populates="product")
    inventory_records = relationship("InventoryRecord", back_populates="product")

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'category': self.category,
            'unit_price': self.unit_price,
            'stock': self.stock,
            'min_stock': self.min_stock
        }


class PassengerRecord(Base):
    """客流记录模型"""
    __tablename__ = "passenger_records"

    id = Column(Integer, primary_key=True, index=True)
    station_id = Column(Integer, ForeignKey('stations.id'), nullable=False)
    record_time = Column(DateTime, default=datetime.now)
    passenger_count = Column(Integer, default=0)
    period = Column(String(20))  # morning_peak, evening_peak, noon, other

    # 关系
    station = relationship("Station", back_populates="passenger_records")

    def to_dict(self):
        return {
            'id': self.id,
            'station_id': self.station_id,
            'record_time': self.record_time.isoformat(),
            'passenger_count': self.passenger_count,
            'period': self.period
        }


class SalesRecord(Base):
    """销售记录模型"""
    __tablename__ = "sales_records"

    id = Column(Integer, primary_key=True, index=True)
    station_id = Column(Integer, ForeignKey('stations.id'), nullable=False)
    product_id = Column(Integer, ForeignKey('products.id'), nullable=False)
    quantity = Column(Integer, default=0)
    unit_price = Column(Float, default=0.0)
    total_price = Column(Float, default=0.0)
    sale_time = Column(DateTime, default=datetime.now)

    # 关系
    station = relationship("Station", back_populates="sales_records")
    product = relationship("Product", back_populates="sales_records")

    def to_dict(self):
        return {
            'id': self.id,
            'station_id': self.station_id,
            'product_id': self.product_id,
            'quantity': self.quantity,
            'unit_price': self.unit_price,
            'total_price': self.total_price,
            'sale_time': self.sale_time.isoformat()
        }


class InventoryRecord(Base):
    """库存记录模型"""
    __tablename__ = "inventory_records"

    id = Column(Integer, primary_key=True, index=True)
    station_id = Column(Integer, ForeignKey('stations.id'), nullable=False)
    product_id = Column(Integer, ForeignKey('products.id'), nullable=False)
    quantity = Column(Integer, default=0)
    record_time = Column(DateTime, default=datetime.now)
    note = Column(String(200))

    # 关系
    station = relationship("Station", back_populates="inventory_records")
    product = relationship("Product", back_populates="inventory_records")

    def to_dict(self):
        return {
            'id': self.id,
            'station_id': self.station_id,
            'product_id': self.product_id,
            'quantity': self.quantity,
            'record_time': self.record_time.isoformat(),
            'note': self.note
        }


class SystemConfig(Base):
    """系统配置模型"""
    __tablename__ = "system_configs"

    id = Column(Integer, primary_key=True, index=True)
    config_key = Column(String(50), unique=True, index=True)
    config_value = Column(String(500))
    description = Column(String(200))
    updated_at = Column(DateTime, default=datetime.now)

    def to_dict(self):
        return {
            'id': self.id,
            'config_key': self.config_key,
            'config_value': self.config_value,
            'description': self.description,
            'updated_at': self.updated_at.isoformat()
        }
