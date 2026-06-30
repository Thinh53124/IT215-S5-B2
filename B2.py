"""
Phần 1: Test case phát hiện lỗi

Test case 1:
- Dữ liệu gửi lên:
    student_id = "SV001"
    course_id = 1
- Kết quả hiện tại:
    API vẫn tạo thành công bản ghi đăng ký mới.
- Kết quả đúng mong muốn:
    API trả về HTTP 400 với thông báo "Student already enrolled in this course".
- Lỗi phát hiện:
    Không kiểm tra đăng ký trùng của học viên trong cùng khóa học.

Test case 2:
- Dữ liệu gửi lên:
    student_id = "SV002"
    course_id = 1
- Kết quả hiện tại:
    API vẫn tạo thành công bản ghi đăng ký mới.
- Kết quả đúng mong muốn:
    API trả về HTTP 400 với thông báo "Student already enrolled in this course".
- Lỗi phát hiện:
    Cho phép một học viên đăng ký cùng một khóa học nhiều lần.
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

enrollments = [
    {
        "id": 1,
        "student_id": "SV001",
        "course_id": 1
    },
    {
        "id": 2,
        "student_id": "SV002",
        "course_id": 1
    }
]

class EnrollmentCreate(BaseModel):
    student_id: str
    course_id: int

@app.post("/enrollments", status_code=201)
def create_enrollment(enrollment: EnrollmentCreate):
    for e in enrollments:
        if (
            e["student_id"] == enrollment.student_id
            and e["course_id"] == enrollment.course_id
        ):
            raise HTTPException(
                status_code=400,
                detail="Student already enrolled in this course"
            )

    new_enrollment = {
        "id": len(enrollments) + 1,
        "student_id": enrollment.student_id,
        "course_id": enrollment.course_id
    }

    enrollments.append(new_enrollment)

    return {
        "message": "Enroll successfully",
        "data": new_enrollment
    }