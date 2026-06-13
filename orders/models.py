from sqlalchemy import Column, String, Integer, Text, ForeignKey, UniqueConstraint, Numeric,Boolean
from sqlalchemy.orm import relationship
from sqlalchemy import Enum as SAEnum
from database import Base
from enum import Enum
from shared.mixins import TimeStampMixin


PENDING, PROCESSING, SHIPPED, DELIVERED, CANCELLED = (
    "pending", "processing", "shipped", "delivered", "cancelled"
)

class OrderStatus(Enum):
    pending = PENDING
    processing = PROCESSING
    shipped = SHIPPED
    delivered = DELIVERED
    cancelled = CANCELLED


class PaymentMethod(Enum):
    cash = "cash"
    card = "card"


class Order(Base, TimeStampMixin):
    __tablename__ = 'orders'
    id = Column(Integer,primary_key=True)
    ordinary_user_id =  Column(Integer, ForeignKey('users.id', ondelete='CASCADE'))
    order_status = Column(SAEnum(OrderStatus), nullable=False, default=OrderStatus.pending)
    total = Column(Numeric(precision=10, scale=2), nullable=False)
    address = Column(String(100), nullable= False)
    phone = Column(String(13), nullable= False)
    note = Column(String(13), nullable= False)
    payment_method = Column(SAEnum(PaymentMethod), nullable=False, default=PaymentMethod.cash)
    is_paid = Column(Boolean,default=False)

    ordinary_user = relationship('User', back_populates='orders')
    items = relationship('OrderItem', back_populates='order')


class OrderItem(Base, TimeStampMixin):
    __tablename__ = 'orderitems'
    id = Column(Integer,primary_key=True)
    order_id =  Column(Integer, ForeignKey('orders.id', ondelete='CASCADE'))
    product_id =  Column(Integer, ForeignKey('products.id', ondelete='CASCADE'))
    price = Column(Numeric(precision=10, scale=2), nullable= False)
    quantity = Column(Integer, nullable= False)

    order = relationship('Order', back_populates='items')
    product = relationship('Product', back_populates='order_items')

