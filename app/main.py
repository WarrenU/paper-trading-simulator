from fastapi import FastAPI

app = FastAPI(title="Paper Trading Simulator")

@app.get("/")
def root():
    return {"message": "Welcome to the Paper Trading Simulator API"}
