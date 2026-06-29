from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"},
]

@app.get("/students")
def get_students():
    return students

# Sửa lỗi sai endpoint.
# Sửa tên hàm cho đúng nghiệp vụ.
# Sửa trả về toàn bộ danh sách sinh viên.