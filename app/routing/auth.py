
from datetime import datetime
from services.user import UserService
from db.tables import User
from fastapi import APIRouter, Response
from models.auth import Login, Registration
from sqlalchemy.orm import Session
from db.database import engine
import uuid
from itsdangerous import URLSafeSerializer

auth_s = URLSafeSerializer("super-secret-key", "auth")

router = APIRouter(tags=["login"])


@router.post("/registration")
def registration(data: Registration, response: Response):
    value = uuid.uuid4()
    user = User(id=str(value), name=data.name, password=data.password, email=data.email)

    with Session(engine) as session:
     session.add(user)
     session.commit()

    token = auth_s.dumps({"id":str(value), "time": str(datetime.now())})
    response.set_cookie(key="session_token", value=token, max_age=300, httponly=True)
    return {"resalt": 'ok'}

@router.post("/login")
def login(data: Login, response: Response):
    user = UserService.find_user(data)
    if user :
      token = auth_s.dumps({"id":str(user.id), "time": str(datetime.now())})
      response.set_cookie(key="session_token", value=token, max_age=300, httponly=True, secure=False)
      return {"name": user.name, "email": user.email}
    else:
       response.status_code = 401
       return {"message": "Unauthorized"}
       
    


