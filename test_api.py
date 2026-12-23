#to test APItesting.py file

from fastapi.testclient import TestClient

from APItesting import app



#TestClient is used to simulate api
client=TestClient(app)#wrap app in TestClient 

#Test Home api

def test_home():
  response=client.get("/")
  #status code check
  assert response.status_code==200 #assert checks  whether api gets the expected result
  #Response data check
  assert response.json()=={"message":"Hello Tuhina"}


#testing add api
def test_add():
  response=client.get("/add?a=78&b=12") #get the route from swagger 
  #status code check
  assert response.status_code==200
  #response data check
  assert response.json()=={"result":50}