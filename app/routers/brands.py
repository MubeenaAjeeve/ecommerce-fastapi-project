from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_user, require_admin
from app.models import Brand, Product, User
from app.schemas import BrandCreate, BrandUpdate, BrandOut

router = APIRouter(prefix="/api/brands", tags=["Brands"])


# 1. List all brands
@router.get("", response_model=list[BrandOut])
def list_brands(db: Session = Depends(get_db)):
    return db.query(Brand).order_by(Brand.name).all()


# 2. Get brand by ID
@router.get("/{brand_id}", response_model=BrandOut)
def get_brand(brand_id: int, db: Session = Depends(get_db)):
    brand = db.query(Brand).filter(Brand.id == brand_id).first()

    if not brand:
        raise HTTPException(status_code=404, detail="Brand not found")

    return brand


# 3. Create brand (Admin only)
@router.post("", response_model=BrandOut, status_code=201)
def create_brand(
    data: BrandCreate,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin)
):
    existing = db.query(Brand).filter(Brand.name == data.name).first()

    if existing:
        raise HTTPException(status_code=409, detail="Brand already exists")

    brand = Brand(**data.model_dump())
    db.add(brand)
    db.commit()
    db.refresh(brand)

    return brand


# 4. Update brand (Admin only)
@router.put("/{brand_id}", response_model=BrandOut)
def update_brand(
    brand_id: int,
    data: BrandUpdate,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin)
):
    brand = db.query(Brand).filter(Brand.id == brand_id).first()

    if not brand:
        raise HTTPException(status_code=404, detail="Brand not found")

    changes = data.model_dump(exclude_unset=True)

    if "name" in changes and changes["name"] is None:
        raise HTTPException(status_code=400, detail="Brand name cannot be empty")

    if "name" in changes:
        existing = db.query(Brand).filter(
            Brand.name == changes["name"],
            Brand.id != brand_id
        ).first()

        if existing:
            raise HTTPException(status_code=409, detail="Brand name already exists")

    for key, value in changes.items():
        setattr(brand, key, value)

    db.commit()
    db.refresh(brand)

    return brand


# 5. Delete brand (Admin only)
@router.delete("/{brand_id}", status_code=204)
def delete_brand(
    brand_id: int,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin)
):
    brand = db.query(Brand).filter(Brand.id == brand_id).first()

    if not brand:
        raise HTTPException(status_code=404, detail="Brand not found")

    products_exist = db.query(Product).filter(
        Product.brand_id == brand_id
    ).first()

    if products_exist:
        raise HTTPException(
            status_code=409,
            detail="Cannot delete brand because products are linked to it"
        )

    db.delete(brand)
    db.commit()