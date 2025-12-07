import uuid
from fastapi import APIRouter, Depends
from app.forms import UserCreateForm, UserLoginForm
from app.model import connect_db, User, AuthToken
from app.util import get_password_hash
from app.auth import check_auth_token

router = APIRouter()

@router.get("/")
def root():
    return {"message": "Hello World"}

@router.post("/login")
def login(user_form: UserLoginForm, database=Depends(connect_db)):
    user = database.query(User).filter(User.email == user_form.email).one_or_none()
    if not user or get_password_hash(user_form.password) != user.password:
        return {"message": "Login NOT Successfully"}
    
    auth_token = AuthToken(token=str(uuid.uuid4()), user_id=user.id)
    database.add(auth_token)
    database.commit()
    return {"token": auth_token.token}
