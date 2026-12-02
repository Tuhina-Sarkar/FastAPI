#OAuth2 +JWT + Password Hashing
#need for this:      if we store the password as a plain text , it may be leaked so we need password hashing along with token based authentication   (fully secure)
# for this we need to install jwt library ,Oauth2 , multipart library: pip install "python-jose" "python-multipart" "passlib[bcrypt]"
from fastapi import FastAPI,Depends,HTTPException
from jose import jwt
from datetime import datetime,timezone,timedelta
from fastapi.security import OAuth2PasswordBearer,OAuth2PasswordRequestForm
from passlib.context import CryptContext

app=FastAPI()

#JWT Config
SECRET_KEY="mysecret"
ALGORITHM="HS256"
ACCESS_TOKEN_EXPIRE_MINUTES=30

#password hashing setup
pwd_context=CryptContext(schemes=["bcrypt"],deprecated="auto")

#OAuth setup
OAuth2_schema=OAuth2PasswordBearer(tokenUrl="login")

#dummy userdatabase
fake_user_db={
  "admin":{
    "username":"admin",
    "hashed_password":pwd_context.hash("1234")
  }
}

#Hash Password(one time setup)
def hash_password(password:str):
  return pwd_context.hash(password)

#verify_password
def verify_password(plain_password,hashed_password):
  return pwd_context.verify(plain_password,hashed_password)

#create_token
def create_token(data:dict):
  to_encode=data.copy()
  expire=datetime.now(timezone.utc)+timedelta(minutes=30)
  to_encode.update({
    "exp":expire
  })
  token=jwt.encode(to_encode,SECRET_KEY,ALGORITHM)
  return token

#login api(OAuth2 form)
@app.post("/login")
def login(form_data:OAuth2PasswordRequestForm=Depends()):
  user=fake_user_db.get(form_data.username)
  if not user or not verify_password(form_data.password,user["hashed_password"]):
    raise HTTPException(
      status_code=400,
      detail="Invalid Username or password"
    )
  access_token=create_token({"sub":form_data.username})

  return{
    "access_token":access_token,
    "Token_type":"bearer"
  }

#token verify
def verify_token(token:str=Depends(OAuth2_schema)):
  try:
    payload=jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
    username:str=payload.get("sub")
    if username is None:
      raise HTTPException(
        status_code=401,
        detail="Invalid Token"
      )
    return username;
  except jwt.JWTError:
    raise HTTPException(
      status_code=401,
      detail="Invalid token"
    )

#protected route
@app.get("/protected")
def protected_route(username:str=Depends(verify_token)):
  return{
    "message":f"Hello {username}, You have access to this protected route",
    "user":username
  }   


# flow:
# 1:token generate
# 2:token authorise
# 3: after authorise only we can access the token in the entire program


# What is OAuth2? -> it is an authorisation framework which provides token based authorisation
# why password hashing is used? -> to provide security as password in plain text is prone to be leaked
#What is the use of jwt? ->to authenticate user , and to provide secure api
# what is OAuth2PasswordBearer -> to extract token from request header