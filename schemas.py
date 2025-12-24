from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Courses(BaseModel):
    course_name: Optional[str]=None
    description: Optional[str]=None
    duration: Optional[str]=None


class ReadCourses(BaseModel):
    course_name: Optional[str]=None
    description: Optional[str]=None
    duration: Optional[str]=None
    class Config:
        from_attributes = True


class Enrollments(BaseModel):
    student_id: Optional[int]=None
    course_id: Optional[int]=None
    enrollment_date: Optional[datetime.date]=None


class ReadEnrollments(BaseModel):
    student_id: Optional[int]=None
    course_id: Optional[int]=None
    enrollment_date: Optional[datetime.date]=None
    class Config:
        from_attributes = True


class MaysonRequestLogger(BaseModel):
    ts_utc: datetime.time
    method: Optional[str]=None
    path: Optional[str]=None
    status_code: Optional[int]=None
    duration_ms: Optional[Any]=None
    client_ip: Optional[str]=None
    user_agent: Optional[str]=None
    content_length: Optional[int]=None
    style: Optional[str]=None
    message: Optional[str]=None


class ReadMaysonRequestLogger(BaseModel):
    ts_utc: datetime.time
    method: Optional[str]=None
    path: Optional[str]=None
    status_code: Optional[int]=None
    duration_ms: Optional[Any]=None
    client_ip: Optional[str]=None
    user_agent: Optional[str]=None
    content_length: Optional[int]=None
    style: Optional[str]=None
    message: Optional[str]=None
    class Config:
        from_attributes = True


class Students(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None


class ReadStudents(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    class Config:
        from_attributes = True




class PostEnrollments(BaseModel):
    student_id: Optional[int]=None
    course_id: Optional[int]=None
    enrollment_date: Optional[Any]=None

    class Config:
        from_attributes = True



class PostCourses(BaseModel):
    course_name: Optional[str]=None
    description: Optional[str]=None
    duration: Optional[str]=None

    class Config:
        from_attributes = True



class PostMaysonRequestLogger(BaseModel):
    ts_utc: Any = Field(...)
    method: Optional[str]=None
    path: Optional[str]=None
    status_code: Optional[int]=None
    duration_ms: Optional[str]=None
    client_ip: Optional[str]=None
    user_agent: Optional[str]=None
    content_length: Optional[int]=None
    style: Optional[str]=None
    message: Optional[str]=None

    class Config:
        from_attributes = True



class PutCoursesId(BaseModel):
    id: int = Field(...)
    course_name: Optional[str]=None
    description: Optional[str]=None
    duration: Optional[str]=None

    class Config:
        from_attributes = True



class PutEnrollmentsId(BaseModel):
    id: int = Field(...)
    student_id: Optional[int]=None
    course_id: Optional[int]=None
    enrollment_date: Optional[Any]=None

    class Config:
        from_attributes = True



class PutStudentsId(BaseModel):
    id: int = Field(...)
    name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None

    class Config:
        from_attributes = True



class PutMaysonRequestLoggerId(BaseModel):
    id: int = Field(...)
    ts_utc: Any = Field(...)
    method: Optional[str]=None
    path: Optional[str]=None
    status_code: Optional[int]=None
    duration_ms: Optional[str]=None
    client_ip: Optional[str]=None
    user_agent: Optional[str]=None
    content_length: Optional[int]=None
    style: Optional[str]=None
    message: Optional[str]=None

    class Config:
        from_attributes = True



class PostStudents(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetStudentsIdQueryParams(BaseModel):
    """Query parameter validation for get_students_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMaysonRequestLoggerIdQueryParams(BaseModel):
    """Query parameter validation for delete_mayson_request_logger_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCoursesIdQueryParams(BaseModel):
    """Query parameter validation for get_courses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCoursesIdQueryParams(BaseModel):
    """Query parameter validation for delete_courses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetEnrollmentsIdQueryParams(BaseModel):
    """Query parameter validation for get_enrollments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteEnrollmentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_enrollments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteStudentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_students_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMaysonRequestLoggerIdQueryParams(BaseModel):
    """Query parameter validation for get_mayson_request_logger_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
