from sqlalchemy import Column, String, Integer, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy import Enum as SAEnum
from database import Base
from enum import Enum
from shared.mixins import TimeStampMixin


class UserRole(str, Enum):
    seller = 'seller'
    ordinary_user = 'ordinary_user'


class User(Base, TimeStampMixin):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String(40), nullable=False)
    last_name = Column(String(40), nullable=False)
    role = Column(SAEnum(UserRole), nullable=False, default=UserRole.ordinary_user)

    products = relationship('Product', back_populates='seller')
    cart = relationship("Cart", back_populates="ordinary_user", uselist=False)  
    order = relationship("Order", back_populates="ordinary_user")  
    saved_products = relationship("Saved", back_populates="ordinary_user")
    comments = relationship("Comment", back_populates="ordinary_user")