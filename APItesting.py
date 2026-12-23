#why api testing is necessary? -> suppose you created an api but it is crashing in the middle or there are any errors or it is failing in production to prevent all of these we need to test apis :keeps our code reliable ,we can safely deploy it 
#we instally pytest to do so
from fastapi import FastAPI

app=FastAPI()

@app.get("/")
def home():
  return {
    "message":"Hello Tuhina"
  }

@app.get("/add")
def add(a:int,b:int):
  return{
    "result":a+b
  }