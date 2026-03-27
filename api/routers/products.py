"""
商品管理路由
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


@router.get("/products", response_model=schemas.ResponseBase)
async def get_products(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    category: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """获取所有商品列表"""
    if category:
        products = crud.get_products_by_category(db, category)
    else:
        products = crud.get_products(db, skip=skip, limit=limit)
    
    return {
        "code": 200,
        "message": "success",
        "data": {
            "total": len(products),
            "products": [product.to_dict() for product in products]
        }
    }


@router.get("/products/{product_id}", response_model=schemas.ResponseBase)
async def get_product(product_id: int, db: Session = Depends(get_db)):
    """获取指定商品详情"""
    product = crud.get_product(db, product_id)
    if not product:
        raise HTTPException(status_code=404, detail="商品不存在")
    return {
        "code": 200,
        "message": "success",
        "data": product.to_dict()
    }


@router.post("/products", response_model=schemas.ResponseBase)
async def create_product(product: schemas.ProductCreate, db: Session = Depends(get_db)):
    """创建新商品"""
    # 检查商品名是否已存在
    existing = crud.get_product_by_name(db, product.name)
    if existing:
        raise HTTPException(status_code=400, detail="商品名称已存在")
    
    db_product = crud.create_product(
        db,
        name=product.name,
        category=product.category,
        unit_price=product.unit_price,
        stock=product.stock,
        min_stock=product.min_stock
    )
    return {
        "code": 200,
        "message": "商品创建成功",
        "data": db_product.to_dict()
    }


@router.put("/products/{product_id}", response_model=schemas.ResponseBase)
async def update_product(
    product_id: int,
    product: schemas.ProductUpdate,
    db: Session = Depends(get_db)
):
    """更新商品信息"""
    db_product = crud.get_product(db, product_id)
    if not db_product:
        raise HTTPException(status_code=404, detail="商品不存在")
    
    # 如果更新名称，检查是否与其他商品冲突
    if product.name and product.name != db_product.name:
        existing = crud.get_product_by_name(db, product.name)
        if existing:
            raise HTTPException(status_code=400, detail="商品名称已存在")
    
    updated = crud.update_product(
        db,
        product_id,
        name=product.name,
        category=product.category,
        unit_price=product.unit_price,
        stock=product.stock,
        min_stock=product.min_stock
    )
    return {
        "code": 200,
        "message": "商品更新成功",
        "data": updated.to_dict()
    }


@router.delete("/products/{product_id}", response_model=schemas.ResponseBase)
async def delete_product(product_id: int, db: Session = Depends(get_db)):
    """删除商品"""
    db_product = crud.get_product(db, product_id)
    if not db_product:
        raise HTTPException(status_code=404, detail="商品不存在")
    
    crud.delete_product(db, product_id)
    return {
        "code": 200,
        "message": "商品删除成功",
        "data": None
    }


@router.get("/products/{product_id}/sales", response_model=schemas.ResponseBase)
async def get_product_sales(product_id: int, db: Session = Depends(get_db)):
    """获取指定商品的销售记录"""
    product = crud.get_product(db, product_id)
    if not product:
        raise HTTPException(status_code=404, detail="商品不存在")
    
    sales_records = crud.get_sales_records_by_product(db, product_id)
    return {
        "code": 200,
        "message": "success",
        "data": {
            "product_id": product_id,
            "product_name": product.name,
            "total_records": len(sales_records),
            "sales": [record.to_dict() for record in sales_records]
        }
    }
