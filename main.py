
from fastapi import FastAPI

app = FastAPI()


'''

@app.get("/")
def get_example():
    return "message :GET example"

@app.post("/")
def post_example():
    return "message : POST example"

@app.put("/")
def put_example():
    return "message: PUT example"

@app.patch("/")
def patch_example():
    return "message: PATCH example"

@app.delete("/")
def delete_example():
    return "message: DELETE example"

'''
from pydantic import BaseModel
class UserRequest(BaseModel):
    name: str
    email: str
    password: str
    mobile: str
    username: str
    status: str="Active"
    def age_validator(cls,value):
        if value>18:
            raise ValueError


class UserResponse(BaseModel):
    status: bool
    message: str

a=[]
@app.post('/api/auth/register',response_model=UserResponse)

def user_registration(user:UserRequest):

    a.append({"Name":user.name})
    a.append({"Mobile":user.mobile})
    a.append({"Email":user.email})
    a.append({"Password":user.password})
    a.append({"userName":user.username})

    print(a)
    return {
        "status": True,
        "message": "User registered successfully"
    }






