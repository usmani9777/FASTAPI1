from fastapi import APIRouter,HTTPException
from fastapi.responses import JSONResponse
from Model.User import user_Response,user
from memory.Db import Add_Data,Remove_Data,Get_data
from fastapi import Request,Depends

async def admin_only(request: Request):
    if request.headers.get("UserType") != "Admin":
        raise HTTPException(status_code=403, detail="Forbidden")

router = APIRouter(prefix = '/User',tags=["/User"],dependencies=[Depends(admin_only)])

ID = 1

@router.get("/",response_model= list[user_Response] | None)
async def Index():
    try:
        Data = await Get_data()
        if Data:
            return Data
        raise ValueError("THE DATA IS EMPTY")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code = 500 ,detail= str(e))
    
@router.get("/Moiz",response_model= list[user_Response] | None)
async def Index():
    try:
        Data = await Get_data()
        if Data:
            return Data
        raise ValueError("THE DATA IS EMPTY")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code = 500 ,detail= str(e))
    
    
@router.post("/Add_User",response_model= user_Response,status_code=201 )
async def Add_User(Data:user):
    try:
        global ID
        if ID:
            D1 = Data.model_dump()
            D1['ID'] = ID
            ID1 = ID
            ID += 1
            return await Add_Data(D1,ID1)
        raise HTTPException(status_code=404, detail={'Msg':"ID IS NULL"})    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code = 500 ,detail= str(e))
    
