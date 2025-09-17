from fastapi import APIRouter

router = APIRouter()

@router.post("/signup")
def signup():
    return {"message": "User signup endpoint"}

@router.post("/login")
def login():
    return {"message": "User login endpoint"}
