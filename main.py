"""Giao diện dòng lệnh tra cứu số hiệu bưu gửi EMS."""
from buu_gui import Tracker, benchmark, make_codes


def print_menu():
    """In menu chính."""
    print("===== VNPOST - TRA BƯU GỬI EMS =====")
    print("1. Xem bưu gửi trong kho")
    print("2. Nhận bưu gửi")
    print("3. Phát xong bưu gửi")
    print("4. Kiểm tra hàng loạt")
    print("5. Đo so sánh list và set")
    print("6. Thoát")


def show_codes(tracker):
    """In danh sách bưu gửi theo thứ tự tăng dần."""
    for index, code in enumerate(tracker.codes):
        print(f"{index}. {code}")


def show_benchmark():
    """Đo và in thời gian, kích thước hai cấu trúc."""
    print("n | list nhị phân (ms) | set (ms) | list (KB) | set (KB)")
    for size, list_ms, set_ms, list_kb, set_kb in benchmark():
        print(f"{size} | {list_ms:.1f} | {set_ms:.1f} | {list_kb:.0f} | {set_kb:.0f}")


def main():
    """Chạy menu cho đến khi người dùng chọn thoát."""
    tracker = Tracker(make_codes())
    while True:
        print_menu()
        choice = input("Chọn chức năng (1-6): ").strip()
        if choice == "1":
            show_codes(tracker)
        elif choice == "2":
            try:
                code, index = tracker.add(input("Số hiệu: "))
                print(f"Đã nhận {code} ở vị trí {index}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            try:
                code = tracker.deliver(input("Số hiệu: "))
                print(f"Đã phát {code}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            try:
                present, missing = tracker.batch(input("Số hiệu: "))
                total = len(present) + len(missing)
                print(f"Có {len(present)}/{total} số hiệu trong kho")
                if missing:
                    print(f"Không có: {', '.join(missing)}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "5":
            show_benchmark()
        elif choice == "6":
            print(f"Kho còn {len(tracker.codes)} bưu gửi. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")
        print("\n[menu chính]")


if __name__ == "__main__":
    main()
