#web crawling -> automatically extracting any website's data and displaying it on our apis'
#basic web crawling using python
# import requests
# from bs4 import BeautifulSoup

# url="http://example.com" #we want to crawl the example.com website

# response=requests.get(url)

# soup=BeautifulSoup(response.text,"html.parser")#to parse the text

# print(soup.title.text) #to display the titles of soup.text
#end of basic python

#using fastapi
from fastapi import FastAPI
import requests
from bs4 import BeautifulSoup

app=FastAPI()

@app.get("/news")
def get_news():
  url="https://indianexpress.com/"

  response=requests.get(url)

  soup=BeautifulSoup(response.text,"html.parser")

  #we need to display titles here
  title=[]
  for item in soup.find_all("a",class_="topblockNews__sidebarLink"):#a - anchor tag and class name is there
    title.append(item.text)
  return{
    "news":title
  }

#what does BeautifulSoup do? -> parse html