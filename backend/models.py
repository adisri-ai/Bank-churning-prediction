from pydantic import Field, BaseModel, field_validator
from typing import List, Annotated, Optional

class Employee(BaseModel):
    credit_score = Annotated[int, Field(gt=0 , le=1000 , description="Employee credit score")]
    country = Annotated[str, Field(description="Employee country")]
    @field_validator('country')
    @classmethod 
    def validate_country(cls , value):
        if(value != "India"): 
            raise ValueError("We are not allowing services outside india right now..")
        return value