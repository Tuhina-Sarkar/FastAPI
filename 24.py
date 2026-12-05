#file upload and static files
from fastapi import FastAPI,UploadFile,File,HTTPException
from fastapi.staticfiles import StaticFiles
import os
import shutil #a bulit in python module which is used for file and folder operations ex: copy a file,remove etc

app=FastAPI()

#step 1- Ensure uploads folder exist(creating an upload folder)

UPLOAD_DIR="uploads" #a folder called uploads is created automatically if it doesnn exist (logic is written down)

if not os.path.exists(UPLOAD_DIR):
  os.makedirs(UPLOAD_DIR)

#step-2 -static file setup 
# a URL will be created for down command ex: HTTP://127.0.0.1:8080/FILES/<FILENAME>
app.mount("/files",StaticFiles(directory=UPLOAD_DIR),name="files") # using mount users can see files using urls 

#step 3-upload file api
@app.post("/upload")
def upload_file(file:UploadFile=File(...)):#(...) indicates compulsory
  filename=file.filename #extracts the filename for ex: journey.jpg
  file_path=os.path.join(UPLOAD_DIR,filename)  #forms the path by combining ex: uploads/journey.jpg

  if not filename:
    raise HTTPException(
      status_code=400,
      detail="File not selected"
    )
  with open(file_path,"wb")as buffer: #opens a file in the same path with name as buffer to copy the contents of the uploaded file there
    shutil.copyfileobj(file.file,buffer)
    return{
      "message":"File Uploaded Successfully",
      "Filename":filename,
      "file_url":f"https://127.0.0.1:8000/files/{filename}"
    }

#step 4: get fileurl
@app.get("/files/{filename}")
def get_file(filename:str):
  file_path=os.path.join(UPLOAD_DIR,filename)

  if not os.path.exists(file_path):
    raise HTTPException(
      status_code=404,
      detail="File not found"
    )
  return{
    "file_url":f"https://127.0.0.1:8000/files/{filename}"
  }

#test
@app.get("/")
def home():
  return{
    "message":"File Uploaded API running"
  }
            
#what is static file? -> a utility file which we have to send from server to frontend
