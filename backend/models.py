from pydantic import Field, BaseModel, field_validator
from typing import List, Annotated, Optional


class PredictionRequest(BaseModel): 
    credit_score : Annotated[float, Field(..., gt=0, le= 1000, description = "Employee credit score")]
    country : Annotated[str , Field(default="France")]
    gender : Annotated[str, Field(default = "Male")]
    age : Annotated[float, Field(...)]
    tenure : Annotated[int, Field(...)]
    balance : Annotated[float, Field(...)]
    products_number : Annotated[int, Field(...)]
    credit_card : Annotated[str, Field(... , description = "1 if you have a credit card, 0 otherwise")]
    active_member : Annotated[int, Field(... , description = "Are you a active member")]
    estimated_salary : Annotated[float, Field(...)]

class Employee(BaseModel):
    credit_score : Annotated[int, Field(gt=0 , le=1000 , description="Employee credit score")]
    country : Annotated[str, Field(description="Employee country")]
    @field_validator('country')
    @classmethod 
    def validate_country(cls , value):
        if(value != "India"): 
            raise ValueError("We are not allowing services outside india right now..")
        return value