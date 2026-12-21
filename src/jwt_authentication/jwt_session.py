import jwt
import os
from dotenv import load_dotenv
import uvicorn
from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import JSONResponse
from fastapi.security.oauth2 import OAuth2PasswordBearer  
from fastapi.exceptions import HTTPException
from fastapi.routing import APIRouter
from .jwt_model import  create_web_token, verify_web_token
from pydantic import BaseModel

app = FastAPI(title="JWT Authentication",version='0.1.0')

class LoginSchema(BaseModel):
    username : str
    password : str
routers = APIRouter()

@routers.post("/login")
def login(schema : LoginSchema)->JSONResponse:
    """
    """
    if schema.username == "admin" and schema.password == "123":

        #verified user with success then now generate token
        token = create_web_token(user_id=schema.username)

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
def get_user_profile(authorization: str)->JSONResponse:
    """
    """
    if not authorization:
        raise HTTPException(
            status_code=400,
            detail="Invalid Request"
        )
    token = authorization.split(" ")[1]

    user_data = verify_web_token(token)

    return {
        "User":user_data,
        "Message":"Authorized Successfully"}

app.include_router(routers)

if __name__ == "main":
    uvicorn.run(app,host="127.0.0.1",port=8000)


