from pydantic import BaseModel, EmailStr, AnyUrl,Field,field_validator
from typing import List, Dict, Optional,Annotated

class Patient(BaseModel):
    name: str
    age: int
    email: EmailStr
    linkdin_url: AnyUrl
    weight: float
    height: float
    allergies: list[str]
    contact_details: Dict[str, str]
    # decorater
    @field_validator('email')
    @classmethod
    def email_validator(cls,value):
        valid_domains=['hdfc.com','icici.com']
        # abc.gmail.com
        domain_name=value.split('@')[-1]

        if(domain_name not in valid_domains ):
            return ValueError("not in valid email")
        return value
    

    @field_validator('name')
    @classmethod
    def transform_name(cls,value):
        return value.upper()


def insert_patient_data(patient: Patient):
    print("Name:", patient.name)
    print("Age:", patient.age)
    print("Email:", patient.email)
    print("LinkedIn:", patient.linkdin_url)
    print("Weight:", patient.weight)
    print("Height:", patient.height)
    print("Allergies:", patient.allergies)
    print("Contact Details:", patient.contact_details)
    print("Insert complete")

patient_info = {
    "name": "Utkarsh",
    "age": 19,
    "email": "utkarsh@hdfc.com",
    "linkdin_url": "https://www.linkedin.com/in/utkarsh",  # must be valid URL
    "weight": 52.5,
    "height": 172,
    "allergies": ["bimari", "hohyi"],
    "contact_details": {
        "phone_no": "1234567890"
    }
}

patient1 = Patient(**patient_info)
insert_patient_data(patient1)

# field is also used for meta data