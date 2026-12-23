#third party api integration( using json placeholder in browser to get third party apis)
#we need to install requests


#( using simple python)
# import requests
#response=requests.get("https://jsonplaceholder.typicode.com/posts")


# data=response.json() #converting the data into json 
# print(data[:2])#to print all data (to print only 2 field data[:2])
#(end of simple python)

from fastapi import FastAPI,HTTPException
import requests

app=FastAPI()

#get all data
@app.get("/posts")
def get_posts():
  url="https://jsonplaceholder.typicode.com/posts"
  response=requests.get(url)
  return response.json()

#get single data
@app.get("/posts/{post_id}")
def get_post(post_id:int):
  url=f"https://jsonplaceholder.typicode.com/posts/{post_id}"
  response=requests.get(url)
  if response.status_code!=200:
    raise HTTPException(status_code=404,detail="ID not found")

  return response.json()


#what is api integration? ->backend fetches data from other api
# what is the  use of requests library? ->it is used to send http request
#what is the use of .json()-> to convert response into python object
#why do we use third party apis? -> to get ready made service 