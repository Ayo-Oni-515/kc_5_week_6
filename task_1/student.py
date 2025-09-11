import random


# student class
class Student():
    """student class manages all student-related data"""
    def __init__(self,
                 username: str,
                 grade_list: dict):
        self.username = username
        self.grade_list = grade_list


fake_db: str = {}

# seed dummy data
for i in range(10):
    subjects: dict = {"mathematics": 0,
                      "english": 0,
                      "physics": 0,
                      "chemistry": 0}

    student_username: str = f"student-{i}@gmail.com"
    student_subject: dict = subjects

    for subject in student_subject:
        student_subject[subject] += random.randint(0, 100)

    student = Student(student_username, student_subject)
    fake_db[student_username] = student_subject

# print(fake_db, end="\n")
