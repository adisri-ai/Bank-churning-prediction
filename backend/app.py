from fastapi import FastAPI, Path, Query, HTTPException
from fastapi.responses import JSONResponse
from models import Employee
app = FastAPI()

@app.get("/")
def home():
    return ({"message" : "Use our API to query, insert and predict data"})

@app.get("/predict")
def predict(credit_score : float = Query(..., description="Employee credit score" , gt=0), 
            country : str = Query("India" ,description="country of the employee")):
    return ({"message" : "sucessfull"})

@app.post("/insert")
def insert_data(employee: Employee): 
    return JSONResponse(status_code=201, content = {"message" : "Objected created"})
