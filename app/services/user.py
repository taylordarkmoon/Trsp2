from sqlalchemy import select, and_
from db.tables import User
from models.users import UserCreate
from sqlalchemy.orm import Session
from db.database import engine

class UserService:

    # def __init__(self, repository: BookRepository) -> None:
    #     self.repository = repository

    def get_user(self) -> UserCreate:

        return self
    

    def find_user(self) -> UserCreate:
         with Session(engine) as session:
           stmt = select(User).where(and_(User.name == f'{self.name}', User.password == f'{self.password}'))
           user = session.execute(stmt).scalar_one_or_none()

           return user
    

    def get_user_id(self) -> UserCreate:
          with Session(engine) as session:
           user = session.get(User, self)

           return user