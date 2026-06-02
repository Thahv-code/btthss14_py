grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)},
]


def display_grades(book):
    print("--- BẢNG ĐIỂM HỌC SINH ---")
    print(
        f'{"Mã SV":<5} | {"Tên Học Sinh":<20} | {"Điểm Toán":<5} | {"Điểm Anh":<6} | {" ĐTB":<5}'
    )
    print("-" * 58)
    for student in book:
        math_scores = student["info"][0]
        english_scores = student["info"][1]
        avg_scores = (math_scores + english_scores) / 2
        print(
            f"{student['id']:<5} | {student['name']:<20} | {math_scores:<9} | {english_scores:<8} | {avg_scores}"
        )
    print("-" * 58)


def add_student(book):
    while True:
        new_id = input("Nhập mã học sinh mới: ").upper().strip()
        found = False
        for student in book:
            if student["id"] == new_id:
                found = True
                break
        if found:
            print(f"Lỗi: Mã học sinh {new_id} đã tồn tại! Vui lòng nhập mã khác.")
        else:
            break
    name = input("Nhập tên học sinh: ").strip().title()
    math_score = float(input("Nhập điểm Toán: "))
    english_score = float(input("Nhập điểm Anh: "))
    scores = (math_score, english_score)
    new_student = {"id": new_id, "name": name, "info": scores}
    book.append(new_student)
    print(f"Thành công: Đã thêm học sinh {new_id} vào hệ thống!")

def update_scores(book):
    while True:
        update_id = input("Nhập mã học sinh cần cập nhật: ").upper().strip()
        found = False
        for student in book:
            if student["id"] == update_id:
                found = True
                break
        if found == False:
            print(f"Không tìm thấy mã sinh viên {update_id}. Vui lòng nhập mã khác!")
        else:
            break
    new_math_score = float(input("Nhập vào điểm Toán mới: "))
    new_english_score = float(input("Nhập vào điểm Tiếng Anh mới: "))
    student["info"] = (new_math_score, new_english_score)

    print(f"Thành công: Đã cập nhật điểm cho học sinh {update_id}!")

def delete_student(book):
    student_id = input("Nhập mã học sinh cần xóa: ").upper().strip()
    found = False
    for student in book:
        if student["id"] == student_id:
            found = True
            book.remove(student)
            print(f"Thành công: Đã xóa hồ sơ học sinh {student_id} khỏi hệ thống!")
            return
    if found == False:
        print("Lỗi: Không tìm thấy học sinh!")


while True:
    print("""=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===
1. Xem bảng điểm học sinh
2. Thêm hồ sơ học sinh mới
3. Cập nhật điểm số
4. Xóa hồ sơ học sinh
5. Thoát chương trình
================================""")
    choice = input("Chọn chức năng (1-5): ")
    match choice:
        case "1":
            display_grades(grade_book)
        case "2":
            add_student(grade_book)
        case "3":
            update_scores(grade_book)
        case "4":
            delete_student(grade_book)
        case "5":
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ!")