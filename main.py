
"""Chương trình menu dòng lệnh đặt cọc CellphoneS. Chạy: python main.py"""
from dat_coc import make_list, deposit, prioritize, cancel_at, page


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CELLPHONES - ĐẶT CỌC TRƯỚC =====")
    print("1. Xem danh sách")
    print("2. Khách đặt cọc")
    print("3. Chèn khách ưu tiên")
    print("4. Hủy suất theo vị trí")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in Lỗi: <thông báo>."""
    customers = make_list()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ")

        match choice:
            case "1":
                print("1. Toàn bộ  2. Một trang 3 khách")
                sub_choice = input("Chọn cách xem: ")

                match sub_choice:
                    case "1":
                        print(customers.to_text())
                        print(f"Tổng: {customers.count()} khách")

                    case "2":
                        start_text = input("Từ vị trí: ")

                        try:
                            result = page(customers, start_text)

                            for position, code in result:
                                print(f"{position}. {code}")

                        except ValueError as error:
                            print(f"Lỗi: {error}")

                    case _:
                        print("Lựa chọn không hợp lệ.")

            case "2":
                text = input("Nhập mã khách đặt cọc: ")

                try:
                    code, position = deposit(customers, text)
                    print(f"Đã nhận cọc của {code}, vị trí {position}.")

                except ValueError as error:
                    print(f"Lỗi: {error}")

            case "3":
                text = input("Nhập mã khách ưu tiên: ")
                position_text = input("Nhập vị trí muốn chèn: ")

                try:
                    code, position = prioritize(customers, text, position_text)
                    print(f"Đã chèn {code} vào vị trí {position}.")

                except ValueError as error:
                    print(f"Lỗi: {error}")

            case "4":
                position_text = input("Nhập vị trí cần hủy: ")

                try:
                    code, position = cancel_at(customers, position_text)
                    print(f"Đã hủy suất của {code} (vị trí {position}).")

                except ValueError as error:
                    print(f"Lỗi: {error}")

            case "5":
                print("Đã lưu danh sách đặt cọc. Tạm biệt!")
                break

            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
