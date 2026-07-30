from fastapi import APIRouter
from database import users_collection
from models.user import User
from utils.security import hash_password, verify_password
from utils.jwt_handler import create_access_token

router = APIRouter()


@router.post("/register")
def register(user: User):

    existing = users_collection.find_one({"email": user.email})

    if existing:
        return {"status": "User Already Exists"}

    user_data = user.model_dump()

    # Password Hash
    user_data["password"] = hash_password(user.password)

    users_collection.insert_one(user_data)

    return {
        "status": "Registration Successful ✅"
    }


@router.post("/login")
def login(data: dict):

    user = users_collection.find_one({"email": data["email"]})

    if not user:
        return {
            "status": "User Not Found"
        }

    # ===== DEBUG =====
    print("================================")
    print("Entered Password :", data["password"])
    print("Stored Hash      :", user["password"])
    print("Verify Result    :", verify_password(data["password"], user["password"]))
    print("================================")

    if not verify_password(data["password"], user["password"]):
        return {
            "status": "Invalid Password"
        }

    token = create_access_token(
        {
            "email": user["email"],
            "name": user["name"]
        }
    )

    return {
        "status": "Login Successful ✅",
        "token": token,
        "user": user["name"]
    }