from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Students(BaseModel):
    name: str
    email: str


class ReadStudents(BaseModel):
    name: str
    email: str
    class Config:
        from_attributes = True


class Courses(BaseModel):
    course_name: str
    credits: int


class ReadCourses(BaseModel):
    course_name: str
    credits: int
    class Config:
        from_attributes = True


class Enrollments(BaseModel):
    student_id: Optional[int]=None
    course_id: Optional[int]=None


class ReadEnrollments(BaseModel):
    student_id: Optional[int]=None
    course_id: Optional[int]=None
    class Config:
        from_attributes = True


class Departments(BaseModel):
    department_name: str
    building: Optional[str]=None


class ReadDepartments(BaseModel):
    department_name: str
    building: Optional[str]=None
    class Config:
        from_attributes = True




class PostStudents(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None

    class Config:
        from_attributes = True



class PutStudentsStudentId(BaseModel):
    student_id: Optional[int]=None
    name: Optional[str]=None
    email: Optional[str]=None

    class Config:
        from_attributes = True



class PostCourses(BaseModel):
    course_name: Optional[str]=None
    credits: Optional[int]=None

    class Config:
        from_attributes = True



class PutCoursesCourseId(BaseModel):
    course_id: Optional[int]=None
    course_name: Optional[str]=None
    credits: Optional[int]=None

    class Config:
        from_attributes = True



class PostEnrollments(BaseModel):
    student_id: Optional[int]=None
    course_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutEnrollmentsId(BaseModel):
    id: Optional[int]=None
    student_id: Optional[int]=None
    course_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostDepartments(BaseModel):
    department_name: Optional[str]=None
    building: Optional[str]=None

    class Config:
        from_attributes = True



class PutDepartmentsDepartmentId(BaseModel):
    department_id: Optional[int]=None
    department_name: Optional[str]=None
    building: Optional[str]=None

    class Config:
        from_attributes = True

