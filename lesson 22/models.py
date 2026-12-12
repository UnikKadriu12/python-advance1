from pydantic import (BaseModel,FieldValidationInfo, field_validator,
                      constr, conint)



class User(BaseModel):
    id:int
    name:str
    age:int

    @field_validator('age')
    def age_must_be_positive(cls,v,info:FieldValidationInfo):
        if v<=0:
            raise ValueError("Age must be positive")
        return v

try:
    user = User(id=1,name="Donjeta",age=20)
    print(user)
except ValueError as e:
    print(e)

class Adress(BaseModel):
    street:str
    city:str

adresa1 = Adress(street="Pashkovasa",city="Prishtina")

print(adresa1)


class another_user(BaseModel):
    id: conint(gt=0)
    name:constr(min_length=2,max_length=50)





















