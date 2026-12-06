from decimal import Decimal
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session, joinedload
from app.database import get_db
from app.dependencies import get_current_user
from app.models import CartItem, Order, OrderItem, Product, User
from app.schemas import OrderOut

router = APIRouter(prefix="/api/orders", tags=["Orders"])

@router.post("/checkout", response_model=OrderOut, status_code=201)
def checkout(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    cart = db.query(CartItem).options(joinedload(CartItem.product)).filter(CartItem.user_id == user.id).all()
    if not cart:
        raise HTTPException(status_code=400, detail="Your cart is empty")
    total = Decimal("0.00")
    order_items = []
    for item in cart:
        product = db.query(Product).filter(Product.id == item.product_id).with_for_update().first()
        if not product or not product.is_active:
            raise HTTPException(status_code=400, detail=f"Product {item.product_id} is unavailable")
        if product.stock < item.quantity:
            raise HTTPException(status_code=400, detail=f"Insufficient stock for {product.name}")
        unit_price = Decimal(str(product.price))
        total += unit_price * item.quantity
        order_items.append((product, item.quantity, unit_price))
    order = Order(user_id=user.id, total_amount=total, status="placed")
    db.add(order); db.flush()
    for product, quantity, unit_price in order_items:
        product.stock -= quantity
        db.add(OrderItem(order_id=order.id, product_id=product.id, product_name=product.name,
                         unit_price=unit_price, quantity=quantity))
    for item in cart:
        db.delete(item)
    db.commit()
    return db.query(Order).options(joinedload(Order.items)).filter(Order.id == order.id).first()

@router.get("", response_model=list[OrderOut])
def my_orders(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    return db.query(Order).options(joinedload(Order.items)).filter(Order.user_id == user.id).order_by(Order.id.desc()).all()

@router.get("/{order_id}", response_model=OrderOut)
def get_order(order_id: int, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    order = db.query(Order).options(joinedload(Order.items)).filter(Order.id == order_id, Order.user_id == user.id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order
