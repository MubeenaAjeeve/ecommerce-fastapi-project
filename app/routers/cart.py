from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.dependencies import get_current_user
from app.models import CartItem, Product, User
from app.schemas import CartItemCreate, CartItemOut

router = APIRouter(prefix="/api/cart", tags=["Shopping Cart"])

@router.get("", response_model=list[CartItemOut])
def view_cart(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    return db.query(CartItem).filter(CartItem.user_id == user.id).all()

@router.post("/items", response_model=CartItemOut, status_code=201)
def add_to_cart(data: CartItemCreate, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    product = db.query(Product).filter(Product.id == data.product_id, Product.is_active.is_(True)).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    if product.stock < data.quantity:
        raise HTTPException(status_code=400, detail="Insufficient stock")
    item = db.query(CartItem).filter(CartItem.user_id == user.id, CartItem.product_id == product.id).first()
    if item:
        if product.stock < item.quantity + data.quantity:
            raise HTTPException(status_code=400, detail="Insufficient stock")
        item.quantity += data.quantity
    else:
        item = CartItem(user_id=user.id, product_id=product.id, quantity=data.quantity)
        db.add(item)
    db.commit(); db.refresh(item)
    return item

@router.patch("/items/{item_id}", response_model=CartItemOut)
def update_cart_item(item_id: int, quantity: int, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    if quantity < 1:
        raise HTTPException(status_code=400, detail="Quantity must be at least 1")
    item = db.query(CartItem).filter(CartItem.id == item_id, CartItem.user_id == user.id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Cart item not found")
    if item.product.stock < quantity:
        raise HTTPException(status_code=400, detail="Insufficient stock")
    item.quantity = quantity
    db.commit(); db.refresh(item)
    return item

@router.delete("/items/{item_id}", status_code=204)
def remove_cart_item(item_id: int, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    item = db.query(CartItem).filter(CartItem.id == item_id, CartItem.user_id == user.id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Cart item not found")
    db.delete(item); db.commit()
