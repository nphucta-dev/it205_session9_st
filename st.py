"""


1. Input

- Lựa chọn menu: int
- Mã đơn hàng: str

----------------------------------------------------------

2. Output

- Danh sách đơn hàng hiện tại.
- Kết quả gán tài xế cho đơn hàng.
- Kết quả cập nhật trạng thái đơn hàng.
- Kết quả hủy đơn hàng.
- Các thông báo lỗi khi dữ liệu không hợp lệ.
- Thông báo thoát chương trình.


1. Sử dụng List để lưu danh sách đơn hàng.

Ví dụ:

order_list = [
    "GE001 - PENDING",
    "GE002 - ASSIGNED",
    "GE003 - DELIVERING"
]

----------------------------------------------------------

2. Sử dụng vòng lặp while True để hiển thị menu liên tục
cho đến khi người dùng chọn thoát chương trình.

----------------------------------------------------------

3. Sử dụng match-case để điều hướng chức năng:

case 1:
    Hiển thị danh sách đơn hàng

case 2:
    Gán tài xế cho đơn hàng

case 3:
    Cập nhật trạng thái giao hàng

case 4:
    Hủy đơn hàng

case 5:
    Thoát chương trình

case _:
    Thông báo lựa chọn không hợp lệ

----------------------------------------------------------

4. Các phương thức chuỗi sử dụng:

- strip()
  Xóa khoảng trắng đầu cuối.

- upper()
  Chuyển mã đơn hàng về chữ hoa.

- split(" - ")
  Tách mã đơn hàng và trạng thái.

----------------------------------------------------------

5. Kiểm tra dữ liệu hợp lệ:

- Menu chỉ chấp nhận các lựa chọn từ 1 đến 5.

- Nếu nhập chữ hoặc ký tự khác số:
  Hiển thị thông báo lỗi.

- Khi nhập mã đơn hàng:
  Chuẩn hóa bằng strip() và upper().

- Kiểm tra đơn hàng có tồn tại trong danh sách hay không.

----------------------------------------------------------

6. Xử lý nghiệp vụ:

- Gán tài xế:
  Chỉ cho phép khi trạng thái là PENDING.

- Cập nhật trạng thái:
  ASSIGNED -> DELIVERING
  DELIVERING -> COMPLETED

- Hủy đơn hàng:
  Chỉ cho phép khi trạng thái là
  PENDING hoặc ASSIGNED.
Khởi tạo order_list

while True:

    Hiển thị menu chính

    Nhập lựa chọn

    Kiểm tra dữ liệu nhập có phải số hay không

    match lựa chọn:

        case 1:

            Nếu danh sách rỗng:
                Hiển thị danh sách trống

            Ngược lại:
                Hiển thị toàn bộ đơn hàng


        case 2:

            Nhập mã đơn hàng

            Chuẩn hóa dữ liệu

            Tìm đơn hàng trong danh sách

            Nếu tìm thấy:

                Nếu trạng thái là PENDING:
                    Cập nhật thành ASSIGNED

                Ngược lại:
                    Thông báo không thể gán tài xế

            Nếu không tìm thấy:
                Thông báo không tìm thấy đơn hàng


        case 3:

            Nhập mã đơn hàng

            Tìm đơn hàng

            Nếu trạng thái là ASSIGNED:
                Cập nhật DELIVERING

            Nếu trạng thái là DELIVERING:
                Cập nhật COMPLETED

            Nếu trạng thái khác:
                Hiển thị thông báo phù hợp


        case 4:

            Nhập mã đơn hàng

            Tìm đơn hàng

            Nếu trạng thái là
            PENDING hoặc ASSIGNED:
                Cập nhật CANCELLED

            Ngược lại:
                Hiển thị thông báo phù hợp


        case 5:

            Hiển thị thông báo thoát

            break


        case _:

            Hiển thị:
            "Lựa chọn không hợp lệ, vui lòng nhập lại!"
"""

order_list = [
    "GE001 - PENDING",
    "GE002 - ASSIGNED",
    "GE003 - DELIVERING"
]

while True:
    print("\n===== HỆ THỐNG ĐIỀU PHỐI GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Gán tài xế cho đơn hàng")
    print("3. Cập nhật trạng thái giao hàng")
    print("4. Hủy đơn hàng")
    print("5. Thoát chương trình")

    menu_choice = input("Nhập lựa chọn: ").strip()

    if not menu_choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    menu_choice = int(menu_choice)

    match menu_choice:
        case 1:
            if len(order_list) == 0:
                print("Danh sách đơn hàng hiện đang trống.")
            else:
                print("\nDanh sách đơn hàng hiện tại:")
                for index, order in enumerate(order_list, start=1):
                    print(f"{index}. {order}")

        case 2:
            order_code = input("Nhập mã đơn hàng: ").strip().upper()
            found = False

            for index in range(len(order_list)):
                parts = order_list[index].split(" - ")
                current_code = parts[0].strip().upper()
                current_status = parts[1].strip().upper()

                if current_code == order_code:
                    found = True
                    if current_status == "PENDING":
                        order_list[index] = current_code + " - ASSIGNED"
                        print("Gán tài xế thành công!")
                    else:
                        print("Chỉ có thể gán tài xế cho đơn hàng đang chờ xử lý.")
                    break

            if not found:
                print("Không tìm thấy mã đơn hàng.")

        case 3:
            order_code = input("Nhập mã đơn hàng: ").strip().upper()
            found = False

            for index in range(len(order_list)):
                parts = order_list[index].split(" - ")
                current_code = parts[0].strip().upper()
                current_status = parts[1].strip().upper()

                if current_code == order_code:
                    found = True
                    match current_status:
                        case "ASSIGNED":
                            order_list[index] = current_code + " - DELIVERING"
                            print("Đơn hàng đã chuyển sang trạng thái DELIVERING.")
                        case "DELIVERING":
                            order_list[index] = current_code + " - COMPLETED"
                            print("Đơn hàng đã chuyển sang trạng thái COMPLETED.")
                        case "PENDING":
                            print("Đơn hàng chưa được gán tài xế, không thể chuyển sang trạng thái giao hàng.")
                        case "COMPLETED":
                            print("Đơn hàng đã hoàn tất, không thể cập nhật tiếp.")
                        case "CANCELLED":
                            print("Đơn hàng đã bị hủy, không thể cập nhật.")
                    break

            if not found:
                print("Không tìm thấy mã đơn hàng.")

        case 4:
            order_code = input("Nhập mã đơn hàng: ").strip().upper()
            found = False

            for index in range(len(order_list)):
                parts = order_list[index].split(" - ")
                current_code = parts[0].strip().upper()
                current_status = parts[1].strip().upper()

                if current_code == order_code:
                    found = True
                    match current_status:
                        case "PENDING" | "ASSIGNED":
                            order_list[index] = current_code + " - CANCELLED"
                            print("Hủy đơn hàng thành công!")
                        case "DELIVERING":
                            print("Đơn hàng đang được giao, không thể hủy.")
                        case "COMPLETED":
                            print("Đơn hàng đã hoàn tất, không thể hủy.")
                        case "CANCELLED":
                            print("Đơn hàng đã được hủy trước đó.")
                    break

            if not found:
                print("Không tìm thấy mã đơn hàng.")

        case 5:
            print("Thoát chương trình")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")