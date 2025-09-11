import os
import jwt
from dotenv import load_dotenv
from jwt import PyJWTError
from fastapi import FastAPI, HTTPException, status, Depends

from schema import StudentRegisterModel, StudentLoginModel, StudentGradesModel
from utils import register_student, login, get_grades
from fastapi.security import ( # noqa
    HTTPBasic,
    HTTPBasicCredentials,
    OAuth2PasswordBearer
)


# load environment variables
load_dotenv()
SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")


# application's main entry point
app = FastAPI()
http_basic_security = HTTPBasic()
jwt_security = OAuth2PasswordBearer(tokenUrl="/login/")


@app.post("/register/",
          status_code=status.HTTP_201_CREATED)
async def register_a_student(student_data: StudentRegisterModel):
    """public endpoint: register a student"""
    try:
        register_student(
            student_username=student_data.username,
            student_password=student_data.password
        )
        return {
                "success": True,
                "message": "student registered successfully!"
            }
    except KeyError:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Student has already been registered!"
        )
    except Exception:
        raise HTTPException(
            status_code=404,
            detail="Student registration failed!"
        )


@app.post("/login/",
          status_code=status.HTTP_200_OK)
async def student_login(student_data: StudentLoginModel):
    """public endpoint: user login authentication"""
    try:
        access_token = login(student_username=student_data.username,
                             student_password=student_data.password)

        return {
            "access-token": access_token,
            "token-type": "bearer"
        }
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Incorrect password!"
        )
    except KeyError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email address!"
        )


@app.get("/grades/",
         status_code=status.HTTP_200_OK,
         response_model=StudentGradesModel)
async def get_grade(
        auth_header: HTTPBasicCredentials = Depends(jwt_security)):
    """secure endpoint: retrieve grades for authenticated students"""
    try:
        payload = jwt.decode(
            jwt=auth_header, key=SECRET_KEY, algorithms=[ALGORITHM])
        student_username: str = payload.get("sub")
        output = get_grades(student_username)
        return StudentGradesModel(username=student_username,
                                  grades=output)
    except KeyError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No record for this student!"
        )
    except PyJWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                            detail="Invalid token!")
    except Exception:
        raise HTTPException(
            status_code=status,
            detail="Error retrieving data!"
        )
