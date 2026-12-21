#create an model for creating an web token or verify web token
import jwt
from datetime import datetime, timezone,timedelta
import os
from starlette.exceptions import HTTPException
from dotenv import load_dotenv
from pathlib import Path

load_dotenv()

JWT_Secret_key = os.getenv("JWT_SECRET_KEY")
Token_type = "bearer"

#create an jwt token
def create_web_token(user_id: int)->str:

    #define the payload contain user information
    payload = {
        "sub":user_id,
        "role":"admin",
        "iat":datetime.now(timezone.utc),
        "exp":datetime.now(tz=timezone.utc) + timedelta(minutes=30) #server validates this token only for 30 minutes
    }

    #generate an token
    token = jwt.encode(
        payload=payload,
        key=JWT_Secret_key,
        algorithm="HS256",
        headers={"type":"JWT"}  #additional metadata 
    )

    return token  #this will send to client

#create an function for session verification
def verify_web_token(token: str):
    """
    """
    user_data = jwt.decode(
        token,
        key=JWT_Secret_key,
        algorithms=["HS256"]
    )

    if user_data is None:
        raise HTTPException(
            status=401,
            detail="TOKEN EXPIRED ! Unauthorized Access"
        )

    else:
        return user_data["sub"]  #fetch the user_id


