#asynchronous programming: handling multiple requests at single time(both await and async are used)
#asynchrounous:non blocking execution (if a task is already executing , then another tasks can execute in parallel it doesnt have to wait for the process to complete)
#Performance benefits: 

import time
from fastapi import FastAPI
import asyncio # a module to create async functions (non blocking code)

app=FastAPI()

#synchronized code
# def task():
#   time.sleep(3)
#   return "Done"

@app.get("/")
async def home():
  await asyncio.sleep(3)
  return{
    "message":"Async API"
  }
#async is used to define an sync function whereas await is used to wait for the async operation to complete without blocking 

# Why async matters?
#api calls multiple ho skti h db calls bhi ek sath multiple ho skti h aur external service bhi usime use ho skti h 
#toh sbke liye alag alag time calculate krenge toh humara application bohot slow ho jayega 
#if we use sync then we have to wait for server , other request to finish to start another ,async as well
#but async makes applications fast(performance),better scalability,high consistency
#use api as needed

#asynchronised func
# async def task(): #async creates asynchronised functions
#   await asyncio.sleep(3)  #await waits without blocking others
#   return "Done"