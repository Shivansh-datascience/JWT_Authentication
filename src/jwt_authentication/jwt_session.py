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

        #verified user with success then now generate token
        token = create_web_token(user_id=form_data.username)

        return {
            "Login Verification Status":"Success",
            "token":token,
            "token_type":"bearer"
        }
    else:
        return HTTPException(
            status_code=401,
            detail="Invalid Credentials"
        )

#after successfull login for user role as admin
@routers.get("/Profile")
def get_user_profile(token :str = Depends(oauth2_schema))->JSONResponse:
    """
    """
    if not token:
        raise HTTPException(
            status_code=400,
            detail="Invalid Request"
        )

    user_data = verify_web_token(token)

    return {
        "User":user_data,
        "Message":"Authorized Successfully"}

app.include_router(routers)

if __name__ == "main":
    uvicorn.run(app,host="127.0.0.1",port=8000)


