from sqlalchemy import Column, String, Integer, Text, ForeignKey, UniqueConstraint, Numeric
from sqlalchemy.orm import relationship
from database import Base
from shared.mixins import TimeStampMixin



class Category(Base, TimeStampMixin):
    __tablename__ = 'categories' 
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable= False,index = True)

    products = relationship('Product', back_populates='category')


class Product(Base, TimeStampMixin):
    __tablename__ = 'products' 
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable= False,index = True)
    desc = Column(Text)
    price = Column(Numeric(precision=10, scale=2), nullable= False)
    stock = Column(Integer, nullable= False)
    photo = Column(String)

    seller_id =  Column(Integer, ForeignKey('users.id', ondelete='CASCADE'))
    category_id =  Column(Integer, ForeignKey('categories.id', ondelete='CASCADE'))

    seller = relationship('User', back_populates='products')
    category = relationship('Category', back_populates='products')
    comments = relationship('Comment', back_populates='product')
    cart_items = relationship('CartItem', back_populates='product')
    order_items = relationship('OrderItem', back_populates='product')


class Cart(Base, TimeStampMixin):
    __tablename__ = 'carts' 
    id = Column(Integer, primary_key=True, index=True)
    ordinary_user_id =  Column(Integer, ForeignKey('users.id', ondelete='CASCADE'))

    ordinary_user = relationship('User', back_populates='cart')
    items = relationship('CartItem', back_populates='cart')



class CartItem(Base, TimeStampMixin):
    __tablename__ = 'cartitems' 
    id = Column(Integer, primary_key=True, index=True)
    cart_id =  Column(Integer, ForeignKey('carts.id', ondelete='CASCADE'))
    ordinary_user_id =  Column(Integer, ForeignKey('users.id', ondelete='CASCADE'))
    product_id =  Column(Integer, ForeignKey('products.id', ondelete='CASCADE'))
    quantity = Column(Integer, nullable= False)

    cart = relationship('Cart', back_populates='items')
    product = relationship('Product', back_populates='cart_items')



class Comment(Base, TimeStampMixin):
    __tablename__ = 'comments'
    id = Column(Integer, primary_key=True, index=True)
    product_id =  Column(Integer, ForeignKey('products.id', ondelete='CASCADE'))
    content = Column(Text, nullable=False)
    ordinary_user_id =  Column(Integer, ForeignKey('users.id', ondelete='CASCADE'))

    ordinary_user = relationship('User', back_populates='comments')
    product = relationship('Product', back_populates='comments')


class Saved(Base, TimeStampMixin):
    __tablename__ = 'saved_products'
    id = Column(Integer, primary_key=True, index=True)
    ordinary_user_id =  Column(Integer, ForeignKey('users.id', ondelete='CASCADE'))
    product_id =  Column(Integer, ForeignKey('products.id', ondelete='CASCADE'))

    ordinary_user = relationship("User", back_populates="saved_products")
    product = relationship("Product")

    __table_args__ = (
        UniqueConstraint("ordinary_user_id", "product_id", name="uq_user_product"),
    )