import os
import jwt
import json
from dotenv import load_dotenv

from passlib.context import CryptContext

from student import fake_db


# load environment variables
load_dotenv()
SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")


pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def is_json_file(file_path: str = "./students.json") -> bool:
    """checks if json file exists"""
    return os.path.exists(file_path)


def save_to_json(
        data_to_save, file_path: str = "./students.json") -> None:
    """saves data to a json file"""
    existing_data = load_from_json(file_path)
    existing_data.update(data_to_save)

    # handle
    with open(file_path, "w") as data_file:
        json.dump(existing_data, data_file, indent=4)


def load_from_json(file_path: str = "./students.json") -> dict:
    """loads data from a json file"""
    retrieved_data: list = {}

    if is_json_file(file_path):
        with open(file_path, "r") as data_file:
            # read from an existing json file

            try:
                # handle
                # parse existing data in json file
                retrieved_data = json.load(data_file)
            except Exception:
                # returns an empty dictionary if file is empty
                retrieved_data = {}

    else:
        # handle
        with open(file_path, "w") as data_file:
            save_to_json({}, file_path)

    return retrieved_data


def does_student_exist(
        student_username: str, file_path: str = "./students.json") -> bool:
    """returns whether student record exists or not"""
    stored_data: dict = load_from_json(file_path)

    if student_username in stored_data.keys():
        return True

    return False


def hash_password(password: str) -> str:
    """returns a hashed password"""
    return pwd_context.hash(secret=password)


def verify_password(password: str, hash: str) -> bool:
    """verifies if password and hash-value matches"""
    return pwd_context.verify(secret=password, hash=hash)


def create_access_token(data: dict):
    return jwt.encode(payload=data,
                      key=SECRET_KEY, algorithm=ALGORITHM)


def register_student(student_username: str, student_password: str) -> None:
    """registers a student as a user"""
    if not does_student_exist(student_username):
        hashed_password: str = hash_password(password=student_password)
        student_data = {student_username: hashed_password}

        save_to_json(
            data_to_save=student_data
        )
    else:
        raise KeyError


def login(student_username: str, student_password: str):
    """authenticates user via OAuth2 and generates access token"""
    students = load_from_json()

    if does_student_exist(student_username):
        if verify_password(password=student_password,
                           hash=students[student_username]):
            """generate access token for correct password"""

            access_token = create_access_token(data={"sub": student_username})
            return access_token
        else:
            """incorrect password"""

            raise ValueError
    else:
        """unknown user"""

        raise KeyError


def get_grades(student_username: str) -> dict:
    """returns grades for an authenticated student"""
    if does_student_exist(student_username) and (student_username in fake_db):
        """return all results"""
        return fake_db[student_username]
    else:
        """no result available"""
        raise KeyError
