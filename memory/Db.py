from Model.User import user_Response
from fastapi.responses import JSONResponse
User = {}

async def Add_Data(D1:user_Response,ID:int):
    try:
        if ID > 0 and ID not in User.keys():
            User[ID] = D1
            return User[ID]
        else:
            raise ValueError("Invalid ID")
    except Exception as e:
        raise ValueError(str(e))
    
async def Remove_Data(ID:int):
    try:
        if ID > 0 and ID in User.keys():
            del User[ID]
            return True
        else:
            raise ValueError("Invalid ID")
    except Exception as e:
        raise ValueError("Invalid ID")
    
    
async def Get_data():
    try:
        if User.keys():
            return list(User.values())
    except Exception as e:
        raise ValueError("User is Empty")
    
    
    