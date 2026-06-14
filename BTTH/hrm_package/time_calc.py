from datetime import datetime as dt

def evaluate_flex_time(attendance_book):
    print("\nĐÁNH GIÁ VI PHẠM")
    limit_time = dt.strptime("10:00","%H:%M")
    for employee in attendance_book:
        clock_in = employee["times"][0]
        clock_out = employee["times"][1]
        if clock_out is None:
            print(
                f"{employee['id']} - "
                f"Chưa chấm công ra."
            )
            continue
        start_time = dt.strptime(clock_in,"%H:%M")
        end_time = dt.strptime(clock_out,"%H:%M")
        if start_time > limit_time:
            print(
                f"{employee['id']} - "
                f"Vi phạm: Đến muộn quá 90 phút."
            )
        else:
            working_hours = (
                end_time - start_time
            ).seconds / 3600
            if working_hours < 9:
                print(
                    f"{employee['id']} - "
                    f"Vi phạm: Về sớm, chưa hoàn thành đủ 9 tiếng bù giờ."
                )
            else:
                print(
                    f"{employee['id']} - "
                    f"Hợp lệ: Hoàn thành ca làm việc."
                )