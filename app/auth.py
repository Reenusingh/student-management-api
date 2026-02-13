from datetime import datetime, timedelta, timezone
from jose import jwt 
from passlib.context import CryptContext

# Secret key
SECRET_KEY = "SECRET@#$123"
# Algorithm
ALGORITHM = "HS256"

# Password hashing context
pswd_context = CryptContext(schemes=["bcrypt"])

def hash_password(password:str):
    return pswd_context.hash(password)

def verify_password(plain_password:str, hashed_password:str):
    return pswd_context.verify(plain_password, hashed_password)

def create_token(data:dict):
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=30)
    to_encode.update({"exp": expire})
    encode_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encode_jwt

