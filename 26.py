#Environment variables :to use it we use extra library called the python-dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from config import settings
# import ofig import settings
app= FastAPI()
#below we read the env file
# load_dotenv() #when we are calling the load environment we are loading the .env file
origins=settings.origins
# SECRET_KEY=os.getenv("SECRET_KEY")      #inside .getenv method we are using the name where we stored the cesret passwword in .env 
# DB_URL=os.getenv("DB_URL")
app.add_middleware(
  CORSMiddleware,
  allow_origins=origins,
  allow_credentials=True,
  allow_headers=["*"],
  allow_methods=["*"]
)

@app.get("/")
def home():
  return{
    "message":"Cors Enabled"
  }
# 1.(.getenv) is used to read the value of .env file
#2. why dotenv is imp and why is it used? ->because it is not part pf cpde base and it is not loaded or uploaded to git
#3. what is config management? ->application seting ko centralise krna :data ko organise tarieke se manage krna 