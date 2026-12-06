from pydantic import BaseModel

class Student(BaseModel):
    name:str
    age:int
    courses:list[str]

newStudent ={"name":"Ramu","age":"22","courses":["Java"]}
student = Student(**newStudent)
# newStudent = Student(name="Nilkamal", age="22", courses=["Java","python","Go","Rust"])
print(student)