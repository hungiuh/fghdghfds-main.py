order_list = ["GE001", "GE002", "GE003"]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Thêm đơn hàng mới")
    print("3. Xóa đơn hàng theo mã")
    print("4. Thoát chương trình")

    user_choice = input("Vui lòng chọn chức năng (1-4): ").strip()

    match user_choice:
        case "1":
            if not order_list:
                print("Danh sách đơn hàng hiện đang trống.")
            else:
                print("Danh sách đơn hàng hiện tại:")
                for index, order_code in enumerate(order_list, start=1):
                    print(f"{index}. {order_code}")

        case "2":
            new_order = input("Nhập mã đơn hàng mới: ")
            standardized_order = new_order.strip().upper()

            if standardized_order == "":
                print("Mã đơn hàng không được để trống!")
            else:
                order_list.append(standardized_order)
                print(f"Đã thêm đơn hàng {standardized_order} thành công.")

        case "3":
            cancel_order = input("Nhập mã đơn hàng cần xóa: ")
            standardized_cancel = cancel_order.strip().upper()

            if standardized_cancel in order_list:
                order_list.remove(standardized_cancel)
                print(f"Đã xóa đơn hàng {standardized_cancel} thành công.")
            else:
                print("Không tìm thấy mã đơn hàng cần xóa!")

        case "4":
            print("Thoát chương trình.")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")