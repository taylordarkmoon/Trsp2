from sqlalchemy import select, and_
from db.tables import Product
from sqlalchemy.orm import Session
from db.database import engine


class ProductService:
  
  # пока не получилось нормальную миграцию сделать
  def migration_product():
        data =  [
           Product(product_id=123,name="Smartphone",category="Electronics",price=599.99),
           Product(product_id=456,name="Phone Case",category="Accessories",price=19.99),
           Product(product_id=789,name="Iphone",category="Electronics",price=1299.99),
           Product(product_id=101,name="Headphones",category="Accessories",price=99.99),
           Product(product_id=202,name="Smartwatch",category="Electronics",price=299.99)
        ]

        with Session(engine) as session:
         session.add_all(data) 
         session.commit() 
      

  def get_product_id(id):
           with Session(engine) as session:
            product = session.get(Product, id)

            return product
           
  def get_product_param(keyword, category, limit = 10 ):
           print(keyword, category, limit)
           with Session(engine) as session:
            stmt = select(Product).filter(Product.name.ilike(f'%{keyword}%'), Product.category == f'{category}').limit(limit)
            products = session.scalars(stmt).all()
         
            return products