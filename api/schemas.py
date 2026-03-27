"""
Pydantic 模型定义
用于请求和响应的数据验证
"""

from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


# ==================== 基础响应模型 ====================

class ResponseBase(BaseModel):
    """基础响应模型"""
    code: int = 200
    message: str = "success"
    data: Optional[dict] = None


# ==================== 站点相关模型 ====================

class StationBase(BaseModel):
    """站点基础模型"""
    name: str = Field(..., min_length=1, max_length=50)
    line: Optional[str] = Field(None, max_length=20)
    location: Optional[str] = Field(None, max_length=100)
    status: str = Field(default="active")


class StationCreate(StationBase):
    """创建站点请求模型"""
    pass


class StationUpdate(BaseModel):
    """更新站点请求模型"""
    name: Optional[str] = Field(None, min_length=1, max_length=50)
    line: Optional[str] = Field(None, max_length=20)
    location: Optional[str] = Field(None, max_length=100)
    status: Optional[str] = None


class StationResponse(StationBase):
    """站点响应模型"""
    id: int
    
    class Config:
        from_attributes = True


# ==================== 商品相关模型 ====================

class ProductBase(BaseModel):
    """商品基础模型"""
    name: str = Field(..., min_length=1, max_length=50)
    category: str = Field(..., min_length=1, max_length=30)
    unit_price: float = Field(default=0.0, ge=0)
    stock: int = Field(default=0, ge=0)
    min_stock: int = Field(default=10, ge=0)


class ProductCreate(ProductBase):
    """创建商品请求模型"""
    pass


class ProductUpdate(BaseModel):
    """更新商品请求模型"""
    name: Optional[str] = Field(None, min_length=1, max_length=50)
    category: Optional[str] = Field(None, min_length=1, max_length=30)
    unit_price: Optional[float] = Field(None, ge=0)
    stock: Optional[int] = Field(None, ge=0)
    min_stock: Optional[int] = Field(None, ge=0)


class ProductResponse(ProductBase):
    """商品响应模型"""
    id: int
    
    class Config:
        from_attributes = True


class ProductSalesResponse(BaseModel):
    """商品销量响应模型"""
    product_id: int
    product_name: str
    category: str
    total_quantity: int
    total_sales: float
    peak_hour: str


# ==================== 客流相关模型 ====================

class PassengerRecordBase(BaseModel):
    """客流记录基础模型"""
    station_id: int
    passenger_count: int = Field(default=0, ge=0)
    period: Optional[str] = Field(None, max_length=20)


class PassengerRecordCreate(PassengerRecordBase):
    """创建客流记录请求模型"""
    pass


class PassengerRecordResponse(PassengerRecordBase):
    """客流记录响应模型"""
    id: int
    record_time: datetime
    
    class Config:
        from_attributes = True


class StationPassengerResponse(BaseModel):
    """站点客流响应模型"""
    station_id: int
    station_name: str
    total_passengers: int
    morning_peak: int
    evening_peak: int
    noon: int
    other: int


class PeakHourResponse(BaseModel):
    """高峰时段响应模型"""
    period: str
    period_name: str
    passenger_count: int
    percentage: float


class TopStationResponse(BaseModel):
    """TOP站点响应模型"""
    station_id: int
    station_name: str
    line: Optional[str]
    total_passengers: int
    peak_hour: str


# ==================== 销售相关模型 ====================

class SalesRecordBase(BaseModel):
    """销售记录基础模型"""
    station_id: int
    product_id: int
    quantity: int = Field(default=1, ge=1)
    unit_price: float = Field(..., ge=0)


class SalesRecordCreate(SalesRecordBase):
    """创建销售记录请求模型"""
    pass


class SalesRecordResponse(BaseModel):
    """销售记录响应模型"""
    id: int
    station_id: int
    product_id: int
    quantity: int
    unit_price: float
    total_price: float
    sale_time: datetime
    
    class Config:
        from_attributes = True


class SalesTrendResponse(BaseModel):
    """销售趋势响应模型"""
    hour: int
    hour_label: str
    sales_amount: float
    sales_count: int


class CategorySalesResponse(BaseModel):
    """类别销售响应模型"""
    category: str
    sales_amount: float
    sales_count: int
    percentage: float


# ==================== 综合分析模型 ====================

class OverviewResponse(BaseModel):
    """数据概览响应模型"""
    today_passengers: int
    today_sales: float
    active_stations: int
    total_products_sold: int
    yesterday_passengers: int
    yesterday_sales: float
    passenger_growth: float
    sales_growth: float


class RecommendationResponse(BaseModel):
    """建议响应模型"""
    type: str
    title: str
    content: str
    priority: str  # high, medium, low


class AnalysisResponse(BaseModel):
    """综合分析响应模型"""
    overview: OverviewResponse
    recommendations: List[RecommendationResponse]


# ==================== 库存相关模型 ====================

class InventoryRecordBase(BaseModel):
    """库存记录基础模型"""
    station_id: int
    product_id: int
    quantity: int
    note: Optional[str] = Field(None, max_length=200)


class InventoryRecordCreate(InventoryRecordBase):
    """创建库存记录请求模型"""
    pass


class InventoryRecordResponse(InventoryRecordBase):
    """库存记录响应模型"""
    id: int
    record_time: datetime
    
    class Config:
        from_attributes = True


class LowStockAlertResponse(BaseModel):
    """低库存预警响应模型"""
    station_id: int
    station_name: str
    product_id: int
    product_name: str
    current_stock: int
    min_stock: int
    shortage: int
