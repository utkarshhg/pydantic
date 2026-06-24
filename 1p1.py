from pydantic import BaseModel, EmailStr, AnyUrl,Field
from typing import List, Dict, Optional,Annotated

class Patient(BaseModel):
    name: Annotated[str,Field(max_length=50,title="name of patient",description="enter your name",examples="utkarsh")]
    age: int
    email: EmailStr
    linkdin_url: AnyUrl
    weight: float=Field(gt=0, lt=100)
    height: float
    allergies: Optional[List[str]] = None
    contact_details: Dict[str, str]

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
    "email": "utkarsh@gmail.com",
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