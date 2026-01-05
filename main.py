from fastapi import FastAPI
import uvicorn
from api.v1.User import router as R1

app = FastAPI()

app.include_router(R1)

   
if __name__ == "__main__":
    uvicorn.run(app = 'main:app',host = '0.0.0.0' , port = 8000 , reload =True )
    