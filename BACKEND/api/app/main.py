import uvicorn
from fastapi import FastAPI
from .routes import router
from .db import Base, engine

app = FastAPI(title="KYC API Service")

app.include_router(router)

@app.on_event("startup")
def startup():
    Base.metadata.create_all(bind=engine)
    print("✅ Database tables created.")

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
