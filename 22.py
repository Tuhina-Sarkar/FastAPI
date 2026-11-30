#authentication means which user is logging on our system and if that user is a valid user or an unauthorised user(to verify user ): login api,signup api, or token verification , we decide which access is given to the user or not
#JWT -JSON web Token (it is provided after a user logs in , he /she gets a token)that token consists of user's information,secret signature, and tokens  :server verifies the token of the user on every request and based on their token server gets to know user has which permissions to use 
#the token(ex: Bearer ey JhbG...) consists of three things : header(which hashing technique we are using ),payload( thats user's info like his name,laititude ,expiry token),signature(which secret key he is using , which cryptography)
#if token is verified he/she can use it(i.e. access is given) otherwise 401 unauthorised

#Auth Basics :
#  we need to install JWT library as it is available externally by : pip install python-jose
#jose means javascript object signature encryption-a standard which is used to securely signup or encrypt, handle the json data

from fastapi import FastAPI,HTTPException,Depends,Header
from jose import jwt
from datetime import datetime,timedelta,timezone

app=FastAPI()

#creating a secure key to signup the token (a secret key for us)
SECRET_KEY="mysecret"
#now we need to specify which type of encryption algo we are gonna use
ALGORITHM="HS256"   
#now we will create a func of the token


#Create token
def create_token(data:dict):
  to_encode=data.copy() #to copy the original data(payload)
  expire=datetime.now(timezone.utc)+timedelta(minutes=30)  #we also need to specify an expiry date for the token
  to_encode.update({
    "exp":expire
  } )     #now we are adding the expiry to our payload
  token=jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM) #a token is created

  return token

#generate token through  login api

@app.post("/login")
def login(username:str,password:str):
  if (username!="admin" or password!="123@123"):
    raise HTTPException(
      status_code=401,detail="Invalid Username and password"
    )
  else:
    token=create_token({
      "sub":username
    })
    return {
      "access_token":token
    }

#verify token
def verify_token(token:str=Header(None)):

  try:
     payload=jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
     return payload
  except:
    raise HTTPException(
      status_code=401,detail="Invalid or Expired token"
    )

#protected route(only valid users can access it)
@app.get("/secure")
def secure_data(user=Depends(verify_token)):
  return{
    "message":"SEcure data accessed",
    "user":user
  }





