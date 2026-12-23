"""Chương trình menu dòng lệnh đơn thuốc An Khang. Chạy: python main.py"""
from don_thuoc import make_book, add_order, orders_of, top_medicine, cancel_order


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AN KHANG - ĐƠN THUỐC =====")
    print("1. Tạo đơn")
    print("2. Tra cứu theo khách")
    print("3. Hủy đơn")
    print("4. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    # Khởi tạo một lần để các thao tác cùng dùng một sổ.
    book = make_book()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-4): ").strip()
            if choice == "1":
                phone = input("Số điện thoại: ")
                items = input("Thuốc: ")
                order_id = add_order(book, phone, items)
                print(f"Đã tạo đơn {order_id}.")

            elif choice == "2":
                phone = input("Số điện thoại: ")
                print("1. Danh sách đơn  2. Thuốc mua nhiều nhất")
                option = input("Chọn: ").strip()
                if option == "1":
                    print("Các đơn:", ", ".join(orders_of(book, phone)))
                elif option == "2":
                    code, quantity = top_medicine(book, phone)
                    print(f"Mua nhiều nhất: {code} ({quantity})")
                else:
                    print("Lựa chọn không hợp lệ.")

            elif choice == "3":
                order_id = input("Mã đơn: ")
                phone = cancel_order(book, order_id)
                print(f"Đã hủy đơn của khách {phone}.")

            elif choice == "4":
                print(f"Đang lưu {len(book['orders'])} đơn. Tạm biệt!")
                break

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")

        except ValueError as error:
            # Dữ liệu sai chỉ làm hỏng thao tác hiện tại.
            print(f"Lỗi: {error}")
        except EOFError:
            break


if __name__ == "__main__":
    main()
