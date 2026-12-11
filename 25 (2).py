from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app=FastAPI()

#allowed origin for frontend url
origins =[
  "http://localhost:----"  #pasted the url of the frontend here(generally the url of the frontend is written in the env file) # we should not keep the file so open as anyone can open this file and access any confidential info so they must be stored in an .env file
]
#adding CORS middleware
app.add_middleware(
  CORSMiddleware,
  allow_origins=origins, #allowed frontend
  allow_credentials=True,
  allow_methods=["*"], #means it is allowed for everey api such as get post put delete 
  allow_headers=["*"]  #same but allowed for all headers
)
#we will access this api using frontend
@app.get("/")
def home():
  return{
    "message":"CORS ENABLE API"
  }

#what is CORS? - cross object resource sharing to enable the frontend to connect with the backend 