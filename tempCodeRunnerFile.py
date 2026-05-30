students = []

while True:
    print("\n" + "="*30)
    print("      MENU QUẢN LÝ SINH VIÊN      ")
    print("="*30)
    print("1. Thêm sinh viên mới")
    print("2. Hiển thị thông tin tất cả sinh viên")
    print("3. Cập nhật thông tin sinh viên theo id")
    print("4. Xóa sinh viên theo id")
    print("5. Thoát chương trình")
    print("="*30)

    choice = input("Nhập lựa chọn của bạn (1-5): ")

    match choice:
        case '1':
            print("\n--- THÊM SINH VIÊN ---")
            student_id = input("Nhập ID: ")
            name = input("Nhập tên: ")
            age = int(input("Nhập tuổi: "))
            gpa = float(input("Nhập GPA: "))
            
            student = {
                'id': student_id,
                'name': name,
                'age': age,
                'gpa': gpa
            }
            students.append(student)
            print("=> Đã thêm sinh viên thành công!")

        case '2':
            print("\n--- DANH SÁCH SINH VIÊN ---")
            if not students:
                print("Danh sách hiện đang trống.")
            else:
                for s in students:
                    print(f"ID: {s['id']} | Tên: {s['name']} | Tuổi: {s['age']} | GPA: {s['gpa']}")

        case '3':
            print("\n--- CẬP NHẬT THÔNG TIN ---")
            update_id = input("Nhập ID sinh viên cần cập nhật: ")
            found = False
            
            for s in students:
                if s['id'] == update_id:
                    print(f"Thông tin hiện tại - Tên: {s['name']}, Tuổi: {s['age']}, GPA: {s['gpa']}")
                    
                    s['name'] = input("Nhập tên mới: ")
                    s['age'] = int(input("Nhập tuổi mới: "))
                    s['gpa'] = float(input("Nhập GPA mới: "))
                            
                    print("=> Cập nhật thành công!")
                    found = True
                    break
                    
            if not found:
                print("=> Không tìm thấy sinh viên có ID này.")

        case '4':
            print("\n--- XÓA SINH VIÊN ---")
            delete_id = input("Nhập ID sinh viên cần xóa: ")
            
            found = False
            for s in students:
                if s['id'] == delete_id:
                    students.remove(s)
                    print("=> Đã xóa sinh viên thành công!")
                    found = True
                    break
            
            if not found:
                print("=> Không tìm thấy sinh viên có ID này.")

        case '5':
            print("=> Thoát chương trình. Hẹn gặp lại!")
            break

        case _:
            print("=> Lựa chọn không hợp lệ, vui lòng chọn từ 1 đến 5.")