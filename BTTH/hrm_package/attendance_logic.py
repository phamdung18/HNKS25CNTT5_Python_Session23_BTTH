def clock_in(attendance_book):
    employee_id = input("Nhập mã nhân viên: ").strip().upper()
    for employee in attendance_book:
        if employee["id"] == employee_id:
            print("Mã nhân viên đã tồn tại!")
            return
    employee_name = input("Nhập tên nhân viên: ")
    start_time = input("Nhập giờ vào (HH:MM): ")
    attendance_book.append(
        {
            "id": employee_id,
            "name": employee_name,
            "times": (start_time, None)
        }
    )
    print(
        f"Thành công: Đã ghi nhận "
        f"{employee_id} chấm công vào lúc {start_time}!"
    )
def clock_out(attendance_book):
    employee_id = input("Nhập mã nhân viên: ").strip().upper()
    end_time = input("Nhập giờ ra (HH:MM): ")
    for employee in attendance_book:
        if employee["id"] == employee_id:
            old_clock_in = employee["times"][0]
            employee["times"] = (old_clock_in,end_time)
            print(f"Đã ghi nhận giờ ra cho {employee_id}")
            return
    print("Không tìm thấy nhân viên!")