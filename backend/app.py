from fastapi import FastAPI, Path, Query, HTTPException
from fastapi.responses import JSONResponse
from models import Employee, PredictionRequest
from utils.prediction import predict_data
app = FastAPI()

@app.get("/")
def home():
    return ({"message" : "Use our API to query, insert and predict data"})

@app.get("/predict")
def predict(request : PredictionRequest = Query(...)):
    request = dict(request)
    print(request)
    prediction = predict_data(request)
    return JSONResponse(status_code=200 , content = {"prediction" : str(prediction[0])})

@app.post("/insert")
def insert_data(employee: Employee): 
    return JSONResponse(status_code=201, content = {"message" : "Objected created"})
