from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base

mysql_database = "mysql+mysqlconnector://my_user:my_password@db:3306/my_database"

engine = create_engine(mysql_database)

