import pickle 
import json
import pandas as pd
import numpy as np
with open("../models/model.pkl" , "rb") as f:
    global model  
    model = pickle.load(f)
with open("../dataset/config.json" , "r") as f:
    global config 
    config = json.load(f)
def predict_data(data):
    d = {}
    for key,val in data.items():
        d[key] = [val]
    data = pd.DataFrame(d)
    data["credit_score"] = (data["credit_score"] - config["CREDIT_SCORE_MEAN"])/config["CREDIT_SCORE_STD"]
    data["country"] = (data["country"] == config["COUNTRY"]).astype(int)
    data["gender"] = (data["gender"] == config["GENDER"]).astype(int)
    data["age"] = (data["age"]/config["AGE"])
    data["balance"] = (data["balance"] == config["BALANCE"])
    data["estimated_salary"] = (data["estimated_salary"]-config["ESTIMATED_SALARY_MIN"])/(config["ESTIMATED_SALARY_MAX"]-config["ESTIMATED_SALARY_MIN"])
    return np.array(model.predict_proba(data))[0]