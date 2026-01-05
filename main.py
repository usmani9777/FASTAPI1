from fastapi import FastAPI
import uvicorn
from api.v1.User import router as R1
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Your React/Vue URL
    allow_credentials=True,
    allow_methods=["*"], # Allow GET, POST, PUT, DELETE, etc.
    allow_headers=["*"], # Allow all headers
)
app.include_router(R1)

   
if __name__ == "__main__":
    uvicorn.run(app = 'main:app',host = '0.0.0.0' , port = 8000 , reload =True )
    