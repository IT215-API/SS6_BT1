from fastapi import FastAPI, status, HTTPException
from pydantic import BaseModel, Field

courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]

app = FastAPI()


class CourseCreated(BaseModel):
    code: str = Field(min_length=1, strip_whitespace=True)
    name: str = Field(min_length=1, strip_whitespace=True)
    duration: int = Field(gt=0)
    fee: float = Field(ge=0)


@app.get("/courses")
def get_courses(
    keyword: str = None,
    min_fee: float = None,
    max_fee: float = None
):
    result = courses

    if keyword:
        keyword = keyword.lower()
        result = [
            course for course in result
            if keyword in course["name"].lower()
            or keyword in course["code"].lower()
        ]

    if min_fee is not None:
        result = [
            course for course in result
            if course["fee"] >= min_fee
        ]

    if max_fee is not None:
        result = [
            course for course in result
            if course["fee"] <= max_fee
        ]

    return {
        "status": "success",
        "message": "Lấy danh sách khoá học thành công",
        "data": result
    }


@app.get("/courses/{course_id}")
def get_course_by_id(course_id: int):
    for course in courses:
        if course["id"] == course_id:
            return {
                "status": "success",
                "message": "Lấy khoá học thành công",
                "data": course
            }

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Course not found"
    )


@app.post("/courses", status_code=status.HTTP_201_CREATED)
def create_course(course: CourseCreated):
    for item in courses:
        if item["code"].lower() == course.code.lower():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Course code already exists"
            )

    new_course = {
        "id": len(courses) + 1,
        "code": course.code,
        "name": course.name,
        "duration": course.duration,
        "fee": course.fee
    }

    courses.append(new_course)

    return {
        "status": "success",
        "message": "Tạo mới khoá học thành công",
        "data": new_course
    }


@app.put("/courses/{course_id}")
def update_course(course_id: int, course: CourseCreated):
    for index, item in enumerate(courses):
        if item["id"] == course_id:

            for c in courses:
                if c["id"] != course_id and c["code"].lower() == course.code.lower():
                    raise HTTPException(
                        status_code=status.HTTP_400_BAD_REQUEST,
                        detail="Course code already exists"
                    )

            updated_course = {
                "id": course_id,
                "code": course.code,
                "name": course.name,
                "duration": course.duration,
                "fee": course.fee
            }

            courses[index] = updated_course

            return {
                "status": "success",
                "message": "Cập nhật khoá học thành công",
                "data": updated_course
            }

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Course not found"
    )


@app.delete("/courses/{course_id}")
def delete_course(course_id: int):
    for index, course in enumerate(courses):
        if course["id"] == course_id:
            del courses[index]

            return {
                "status": "success",
                "message": "Xoá khoá học thành công"
            }

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Course not found"
    )