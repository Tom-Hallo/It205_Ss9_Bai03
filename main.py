# Bài tập Python
#input
# Người dùng nhập:
# - Lựa chọn menu: int (1-4)
# - Mã đơn hàng: str
#output
# Hiển thị:
# - Danh sách đơn hàng
# - Thông báo thêm/xóa thành công
# - Thông báo lỗi nếu dữ liệu không hợp lệ
# - Thoát chương trình
# Dùng list để lưu đơn hàng

# Dùng:
# append() -> thêm đơn hàng
# remove() -> xóa đơn hàng
# in -> kiểm tra tồn tại

# Chuẩn hóa dữ liệu:
# strip() -> xóa khoảng trắng
# upper() -> chuyển thành in hoa

# Kiểm tra menu hợp lệ:
# if choice not in ["1", "2", "3", "4"]

# Bắt đầu chương trình
# Khởi tạo danh sách đơn hàng
# Lặp vô hạn:
#     Hiển thị menu

#     Nhập lựa chọn

#     Nếu lựa chọn không hợp lệ:
#         Báo lỗi
#         Tiếp tục

#     Nếu chọn 1:
#         Nhập mã đơn hàng
#         Chuẩn hóa dữ liệu
#         Thêm vào list

#     Nếu chọn 2:
#         Hiển thị danh sách đơn hàng

#     Nếu chọn 3:
#         Nhập mã cần xóa
#         Chuẩn hóa dữ liệu

#         Nếu tồn tại:
#             Xóa
#         Ngược lại:
#             Báo không tìm thấy

#     Nếu chọn 4:
#         Thoát chương trình
#         break

delivery_orders = ["GE101", "GE102", "GE103"]

while True:
    print("\n===== MENU =====")

    menu_list = [
        "1. Thêm đơn hàng",
        "2. Hiển thị danh sách",
        "3. Xóa đơn hàng",
        "4. Thoát"
    ]

    for item in menu_list:
        print(item)

    choice = input("Nhập lựa chọn: ").strip()

    match choice:

        case "1":
            order_code = input("Nhập mã đơn hàng: ").strip().upper()

            delivery_orders.append(order_code)

            print("Thêm đơn hàng thành công!")

        case "2":

            if not delivery_orders:
                print("Danh sách đơn hàng đang trống!")
            else:
                print("Danh sách đơn hàng:")

                for index, order in enumerate(delivery_orders, start=1):
                    print(f"{index}. {order}")

        case "3":
            order_code = input("Nhập mã đơn cần xóa: ").strip().upper()

            if order_code in delivery_orders:
                delivery_orders.remove(order_code)
                print("Xóa đơn hàng thành công!")
            else:
                print("Không tìm thấy mã đơn hàng cần xóa!")

        case "4":
            print("Thoát chương trình.")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")