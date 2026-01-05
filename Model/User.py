from pydantic import BaseModel,Field,StrictInt
from typing import Optional 

class user(BaseModel):
    Name : Optional[str] = Field(default= 'Nayal',max_length= 4000)
    Age : int = Field(...,ge= 10)
    Email :str = Field(default='email@gmail.com')
    
class user_Response(BaseModel):
    ID : StrictInt
    Name : Optional[str]
    Age : int
    Email :str
    
    	
# Response body
# Download
# {
#   "Name": "Nayal",
#   "Age": 23,
#   "Email": "nayalusmani@gmail.com",
#   "ID": 5
# }