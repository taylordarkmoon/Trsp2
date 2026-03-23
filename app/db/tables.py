from typing import Annotated
import uuid
from sqlalchemy import UUID, Column, Integer, String, BOOLEAN, func, text, Numeric
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass

PrimaryKeyUUID = Annotated[
    uuid.UUID,
    mapped_column(primary_key=True, default=uuid.uuid4)
]

class User(Base):
    __tablename__ = "users"
  
    # id = Mapped[uuid.UUID] = mapped_column(
    #     String(36), 
    #     primary_key=True, 
    #     server_default=text("UUID()")
    # )
    id = Column(
        String(200),
        primary_key=True, 
        # default=uuid.uuid4, # Provide the callable, not the result of the call
    )
    # id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    
#объеденила поля name и username для регистрации и авторизации 
    name = Column(String(100))
#обзательное поле при регистрации /registration
    email = Column(String(100))
    age = Column(Integer, nullable=True)
    is_subscribed = Column(BOOLEAN, default= False)

#для решистрации
    password= Column(String(100))

class Product(Base):
    __tablename__ = "products"
  
    product_id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100))
    category = Column(String(100))
    price = Column(Numeric(10, 2))


