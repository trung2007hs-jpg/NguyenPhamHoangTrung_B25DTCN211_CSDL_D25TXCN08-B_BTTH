order_list = ["GE001", "GE002", "GE003"]
while True:
    print()
    print("===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Thêm đơn hàng mới")
    print("3. Xóa đơn hàng theo mã")
    print("4. Thoát chương trình")
    choice = input("Nhập lựa chọn: ")
    match choice:
        case "1":
            if len(order_list) == 0:
                print("Danh sách đơn hàng hiện đang trống.")
            else:
                print("Danh sách đơn hàng hiện tại:")
                for i in range(len(order_list)):
                    print(f"{i + 1}. {order_list[i]}")
        case "2":
            new_order = input("Nhập mã đơn hàng mới: ").strip().upper()
            order_list.append(new_order)
            print(f"Đã thêm đơn hàng {new_order} vào danh sách.")
        case "3":
            del_order = input("Nhập mã đơn hàng cần xóa: ").strip().upper()
            if del_order in order_list:
                order_list.remove(del_order)
                print(f"Đã xóa đơn hàng {del_order} khỏi danh sách.")
            else:
                print("Không tìm thấy mã đơn hàng cần xóa!")
        case "4":
            print("Thoát chương trình.")
            break
        case _:
            print("Lựa chọn không hợp lệ!")