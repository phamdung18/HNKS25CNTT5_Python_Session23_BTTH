from tabulate import tabulate

def display_records(attendance_book):
    table_data = []
    for employee in attendance_book:
        clock_in = employee["times"][0]
        if employee["times"][1] is None:
            clock_out = "[Đang làm việc]"
        else:
            clock_out = employee["times"][1]
        table_data.append([
            employee["id"],
            employee["name"],
            clock_in,
            clock_out
        ])
    print("\nBẢNG CHẤM CÔNG")

    print(
        tabulate(
            table_data,
            headers=[
                "Mã NV",
                "Tên Nhân Viên",
                "Giờ Vào",
                "Giờ Ra"
            ],
            tablefmt="grid"
        )
    )