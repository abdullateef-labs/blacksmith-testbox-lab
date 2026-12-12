from fastapi import FastAPI

app = FastAPI(title="Blacksmith Testbox Lab")


@app.get("/")
async def root():
    return {"message": "Hello from Blacksmith Testbox Lab"}


@app.get("/health")
async def health_check():
    return {"status": "ok"}