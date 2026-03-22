from datetime import datetime
from fastapi import APIRouter, Cookie, Depends, Response, Request
from models import users
from models.users import UserCreate
from services.user import UserService
from itsdangerous import URLSafeSerializer

auth_s = URLSafeSerializer("super-secret-key", "auth")

router = APIRouter(prefix="/user", tags=["user"])


# @router.post(
#     "",
#     description="Просто возврат юзера",
# )
# def user(
#         user_data: UserCreate, session_token = Cookie()
# ) -> UserCreate:
#      user = UserService.get_user(user_data)
#      return user


@router.post(
    "",
    description="Юзер и кука",
)
def get_user_data(
    response: Response, request: Request
) :
    token = request.cookies.get("session_token")
    try:
      data = auth_s.loads(token)
    except Exception:
        return {"message": "Unauthorized"}
    
    id = data["id"]
    time = data['time']
    user = UserService.get_user_id(id)
    if user:
        visit_time = datetime.fromisoformat(time)
        now = datetime.now().isoformat()

# если прошло больше 3= и меньше 5 минут
        if now - visit_time < 500 and now - visit_time >= 300:
           response.set_cookie(
                key="session_token", 
                value=token, 
                max_age=300,
                httponly=True
        )
        return user
    else :
       return {"message": "Not Found"}
  
    
    

