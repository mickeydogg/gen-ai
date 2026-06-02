from pydantic import BaseModel

class INFORMATION(BaseModel):
    name : str
    age : int
    salary: float

tell = INFORMATION(
        name = "Vaibhav",
        age = 29,
        salary = 100.090
    )

print(tell)