"""
Sửa endpoint từ /getStudents thành /students.
Hàm get_students() trả về trực tiếp danh sách students thay vì chuyển thành chuỗi.
"""
from fastapi import FastAPI
app = FastAPI()
students = ["Duc", "Binh", "Cuong"]

@app.get("/students")
def get_students():
    return students
