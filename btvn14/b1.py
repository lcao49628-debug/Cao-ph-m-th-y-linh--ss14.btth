grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]


def find_student_by_id(id_input, student_list):
    for index, stu in enumerate(student_list):
            if stu["id"] == id_input:
                return index
    return -1
def input_score(score):
    try:
        score = float(score)
        if 0 <= score <=10:
               return True
        print(" Diem phai tu 0 den 10")
    except:
           print("Hay nhap so hop le")
           return False
def display_grades(book):
       if not book:
              print("Danh sach dang trong")
              return
       print("----Bang Diem Hoc Sinh----")
       print(f"{'Ma SV':<10} {'Ten':<20} {'Toan':<10} {'Anh':<10} {'DTB':<10}")

       for student in book:
              math_score, english_score = student["info"]
              avg = (math_score + english_score) / 2

              print(
                     f"{student['id']:<10}"
                     f"{student['name']:<20}"
                     f"{math_score:< 10.1f}"
                     f"{english_score:<10.1f}"
                     f"{avg:<10.2f}"
              )

while True:
            choice = input(""" 
                === HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===
                    1. Xem bảng điểm học sinh
                    2. Thêm hồ sơ học sinh mới
                    3. Cập nhật điểm số
                    4. Xóa hồ sơ học sinh
                    5. Thoát chương trình
                    ================================
                    Chọn chức năng (1-5):
    """)
            match choice:
                case "1":
                          display_grades(grade_book)
                case "5":
                        print("Thoát chương trình")
                        break