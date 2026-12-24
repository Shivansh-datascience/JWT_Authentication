import jwt
import os
from dotenv import load_dotenv
import uvicorn
from pathlib import Path
from fastapi import FastAPI , Depends , Header
from fastapi.responses import JSONResponse
from fastapi.security.oauth2 import OAuth2PasswordBearer ,OAuth2PasswordRequestForm #can be used in production based for Security Application
from fastapi.exceptions import HTTPException
from fastapi.routing import APIRouter
from .jwt_model import  create_web_token, verify_web_token
from pydantic import BaseModel

app = FastAPI(title="JWT Authentication",version='0.1.0')

class LoginSchema(BaseModel):
    username : str
    password : str
routers = APIRouter()

oauth2_schema = OAuth2PasswordBearer(tokenUrl="login") #token url where we are defining this in API EndPoint

@routers.post("/login")
def login(form_data : OAuth2PasswordRequestForm = Depends())->JSONResponse:
    """
    """
    if form_data.username == "admin" and form_data.password == "123":

        token = create_web_token(user_id=form_data.username)

        return {
            "access_token": token,
            "token_type": "bearer"
        }

        print("Username:", repr(form_data.username))
        print("Password received:", bool(form_data.password))

    raise HTTPException(
        status_code=401,
        detail="Invalid Credentials"
    )

#get the verification from Users with JWT Token
def get_current_user(token : str = Depends(oauth2_schema)):

    user_data = verify_web_token(token)
    if not user_data:
        raise HTTPException(
            status_code=401,
            detail="Invalid Credentials"
        )
    return user_data

#after successfull login for user role as admin
@routers.get("/Profile")
def get_user_profile(customer_data : str = Depends(get_current_user))->JSONResponse:
    """
    """
    if not customer_data:
        raise HTTPException(
            status_code=400,
            detail="Invalid Request"
        )

    return {
        "User":user_data,
        "Message":"Authorized Successfully"}

app.include_router(routers)

if __name__ == "__main__":
    uvicorn.run(app,host="127.0.0.1",port=8000)


