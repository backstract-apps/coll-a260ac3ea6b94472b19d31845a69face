from sqlalchemy.orm import Session, aliased
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_students(db: Session):

    query = db.query(models.Students)

    students_all = query.all()
    students_all = (
        [new_data.to_dict() for new_data in students_all]
        if students_all
        else students_all
    )
    res = {
        "students_all": students_all,
    }
    return res


async def get_students_student_id(db: Session, student_id: int):

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.student_id == student_id))

    students_one = query.first()

    students_one = (
        (
            students_one.to_dict()
            if hasattr(students_one, "to_dict")
            else vars(students_one)
        )
        if students_one
        else students_one
    )

    res = {
        "students_one": students_one,
    }
    return res


async def post_students(db: Session, raw_data: schemas.PostStudents):
    name: str = raw_data.name
    email: str = raw_data.email

    record_to_be_added = {"name": name, "email": email}
    new_students = models.Students(**record_to_be_added)
    db.add(new_students)
    db.commit()
    db.refresh(new_students)
    students_inserted_record = new_students.to_dict()

    res = {
        "students_inserted_record": students_inserted_record,
    }
    return res


async def put_students_student_id(db: Session, raw_data: schemas.PutStudentsStudentId):
    student_id: int = raw_data.student_id
    name: str = raw_data.name
    email: str = raw_data.email

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.student_id == student_id))
    students_edited_record = query.first()

    if students_edited_record:
        for key, value in {
            "name": name,
            "email": email,
            "student_id": student_id,
        }.items():
            setattr(students_edited_record, key, value)

        db.commit()
        db.refresh(students_edited_record)

        students_edited_record = (
            students_edited_record.to_dict()
            if hasattr(students_edited_record, "to_dict")
            else vars(students_edited_record)
        )
    res = {
        "students_edited_record": students_edited_record,
    }
    return res


async def delete_students_student_id(db: Session, student_id: int):

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.student_id == student_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        students_deleted = record_to_delete.to_dict()
    else:
        students_deleted = record_to_delete
    res = {
        "students_deleted": students_deleted,
    }
    return res


async def get_courses(db: Session):

    query = db.query(models.Courses)

    courses_all = query.all()
    courses_all = (
        [new_data.to_dict() for new_data in courses_all] if courses_all else courses_all
    )
    res = {
        "courses_all": courses_all,
    }
    return res


async def get_courses_course_id(db: Session, course_id: int):

    query = db.query(models.Courses)
    query = query.filter(and_(models.Courses.course_id == course_id))

    courses_one = query.first()

    courses_one = (
        (
            courses_one.to_dict()
            if hasattr(courses_one, "to_dict")
            else vars(courses_one)
        )
        if courses_one
        else courses_one
    )

    res = {
        "courses_one": courses_one,
    }
    return res


async def post_courses(db: Session, raw_data: schemas.PostCourses):
    course_name: str = raw_data.course_name
    credits: int = raw_data.credits

    record_to_be_added = {"credits": credits, "course_name": course_name}
    new_courses = models.Courses(**record_to_be_added)
    db.add(new_courses)
    db.commit()
    db.refresh(new_courses)
    courses_inserted_record = new_courses.to_dict()

    res = {
        "courses_inserted_record": courses_inserted_record,
    }
    return res


async def put_courses_course_id(db: Session, raw_data: schemas.PutCoursesCourseId):
    course_id: int = raw_data.course_id
    course_name: str = raw_data.course_name
    credits: int = raw_data.credits

    query = db.query(models.Courses)
    query = query.filter(and_(models.Courses.course_id == course_id))
    courses_edited_record = query.first()

    if courses_edited_record:
        for key, value in {
            "credits": credits,
            "course_id": course_id,
            "course_name": course_name,
        }.items():
            setattr(courses_edited_record, key, value)

        db.commit()
        db.refresh(courses_edited_record)

        courses_edited_record = (
            courses_edited_record.to_dict()
            if hasattr(courses_edited_record, "to_dict")
            else vars(courses_edited_record)
        )
    res = {
        "courses_edited_record": courses_edited_record,
    }
    return res


async def delete_courses_course_id(db: Session, course_id: int):

    query = db.query(models.Courses)
    query = query.filter(and_(models.Courses.course_id == course_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        courses_deleted = record_to_delete.to_dict()
    else:
        courses_deleted = record_to_delete
    res = {
        "courses_deleted": courses_deleted,
    }
    return res


async def get_enrollments(db: Session):

    query = db.query(models.Enrollments)

    enrollments_all = query.all()
    enrollments_all = (
        [new_data.to_dict() for new_data in enrollments_all]
        if enrollments_all
        else enrollments_all
    )
    res = {
        "enrollments_all": enrollments_all,
    }
    return res


async def get_enrollments_id(db: Session, id: int):

    query = db.query(models.Enrollments)
    query = query.filter(and_(models.Enrollments.id == id))

    enrollments_one = query.first()

    enrollments_one = (
        (
            enrollments_one.to_dict()
            if hasattr(enrollments_one, "to_dict")
            else vars(enrollments_one)
        )
        if enrollments_one
        else enrollments_one
    )

    res = {
        "enrollments_one": enrollments_one,
    }
    return res


async def post_enrollments(db: Session, raw_data: schemas.PostEnrollments):
    student_id: int = raw_data.student_id
    course_id: int = raw_data.course_id

    record_to_be_added = {"course_id": course_id, "student_id": student_id}
    new_enrollments = models.Enrollments(**record_to_be_added)
    db.add(new_enrollments)
    db.commit()
    db.refresh(new_enrollments)
    enrollments_inserted_record = new_enrollments.to_dict()

    res = {
        "enrollments_inserted_record": enrollments_inserted_record,
    }
    return res


async def put_enrollments_id(db: Session, raw_data: schemas.PutEnrollmentsId):
    id: int = raw_data.id
    student_id: int = raw_data.student_id
    course_id: int = raw_data.course_id

    query = db.query(models.Enrollments)
    query = query.filter(and_(models.Enrollments.id == id))
    enrollments_edited_record = query.first()

    if enrollments_edited_record:
        for key, value in {
            "id": id,
            "course_id": course_id,
            "student_id": student_id,
        }.items():
            setattr(enrollments_edited_record, key, value)

        db.commit()
        db.refresh(enrollments_edited_record)

        enrollments_edited_record = (
            enrollments_edited_record.to_dict()
            if hasattr(enrollments_edited_record, "to_dict")
            else vars(enrollments_edited_record)
        )
    res = {
        "enrollments_edited_record": enrollments_edited_record,
    }
    return res


async def delete_enrollments_id(db: Session, id: int):

    query = db.query(models.Enrollments)
    query = query.filter(and_(models.Enrollments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        enrollments_deleted = record_to_delete.to_dict()
    else:
        enrollments_deleted = record_to_delete
    res = {
        "enrollments_deleted": enrollments_deleted,
    }
    return res


async def get_departments(db: Session):

    query = db.query(models.Departments)

    departments_all = query.all()
    departments_all = (
        [new_data.to_dict() for new_data in departments_all]
        if departments_all
        else departments_all
    )
    res = {
        "departments_all": departments_all,
    }
    return res


async def get_departments_department_id(db: Session, department_id: int):

    query = db.query(models.Departments)
    query = query.filter(and_(models.Departments.department_id == department_id))

    departments_one = query.first()

    departments_one = (
        (
            departments_one.to_dict()
            if hasattr(departments_one, "to_dict")
            else vars(departments_one)
        )
        if departments_one
        else departments_one
    )

    res = {
        "departments_one": departments_one,
    }
    return res


async def post_departments(db: Session, raw_data: schemas.PostDepartments):
    department_name: str = raw_data.department_name
    building: str = raw_data.building

    record_to_be_added = {"building": building, "department_name": department_name}
    new_departments = models.Departments(**record_to_be_added)
    db.add(new_departments)
    db.commit()
    db.refresh(new_departments)
    departments_inserted_record = new_departments.to_dict()

    res = {
        "departments_inserted_record": departments_inserted_record,
    }
    return res


async def put_departments_department_id(
    db: Session, raw_data: schemas.PutDepartmentsDepartmentId
):
    department_id: int = raw_data.department_id
    department_name: str = raw_data.department_name
    building: str = raw_data.building

    query = db.query(models.Departments)
    query = query.filter(and_(models.Departments.department_id == department_id))
    departments_edited_record = query.first()

    if departments_edited_record:
        for key, value in {
            "building": building,
            "department_id": department_id,
            "department_name": department_name,
        }.items():
            setattr(departments_edited_record, key, value)

        db.commit()
        db.refresh(departments_edited_record)

        departments_edited_record = (
            departments_edited_record.to_dict()
            if hasattr(departments_edited_record, "to_dict")
            else vars(departments_edited_record)
        )
    res = {
        "departments_edited_record": departments_edited_record,
    }
    return res


async def delete_departments_department_id(db: Session, department_id: int):

    query = db.query(models.Departments)
    query = query.filter(and_(models.Departments.department_id == department_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        departments_deleted = record_to_delete.to_dict()
    else:
        departments_deleted = record_to_delete
    res = {
        "departments_deleted": departments_deleted,
    }
    return res
