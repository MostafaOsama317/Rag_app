from fastapi import FastAPI
app = FastAPI()

@app.get("/welcome") # decorator
def welcome():
    return {"message": "Welcome to FastAPI!"}
