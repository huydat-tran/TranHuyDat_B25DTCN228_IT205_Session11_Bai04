# PHÂN TÍCH NGHIỆP VỤ 
# INPUT:
# - Lựa chọn menu (1-5)
# - Mã sản phẩm (string)
# - Số lượng mua / nhập kho (int)
# OUTPUT:
# - Danh sách sản phẩm + trạng thái tồn kho
# - Thông báo bán hàng / nhập kho
# - Báo cáo doanh thu (từng sản phẩm + tổng doanh thu)
# - Sản phẩm bán chạy nhất
# LOGIC CHÍNH:
# - Quản lý danh sách sản phẩm dạng list[dict]
# - Tìm sản phẩm theo product_id (chuẩn hóa: strip + upper)
# - Cập nhật quantity và sold khi bán / nhập
# - Tính doanh thu = price * sold
# RULE KIỂM TRA:
# - Mã sản phẩm phải tồn tại
# - Số lượng phải là số nguyên dương
# - Không bán vượt tồn kho
# - Menu chỉ nhận giá trị 1-5
# EDGE CASE:
# - Mã nhập sai / thừa khoảng trắng → chuẩn hóa lại
# - Sản phẩm không tồn tại → báo lỗi
# - Số lượng sai kiểu / <= 0 → báo lỗi
# - Bán vượt tồn kho → báo lỗi
# - Menu sai → báo "Lựa chọn không hợp lệ"

# BEGIN
# INIT product_list
# WHILE True:
#     INPUT choice
#     CASE 1:
#         FOR product IN list:
#             SET status by quantity
#             PRINT product
#     CASE 2:
#         INPUT id, qty
#         FIND product
#         IF invalid OR not found OR qty > stock:
#             PRINT error
#         ELSE:
#             stock -= qty
#             sold += qty
#             PRINT total
#     CASE 3:
#         INPUT id, qty
#         FIND product
#         IF invalid OR not found:
#             PRINT error
#         ELSE:
#             stock += qty
#             PRINT success
#     CASE 4:
#         FOR product:
#             revenue = price * sold
#         PRINT total + best seller
#     CASE 5:
#         PRINT exit
#         BREAK
#     DEFAULT:
#         PRINT invalid
# END

product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]

while True:
    choice = input("""\n===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====
1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho
2. Bán sản phẩm cho khách hàng
3. Nhập thêm hàng vào kho
4. Xem báo cáo doanh thu
5. Thoát chương trình
===============================================
Lựa chọn của bạn: """)

    match choice:
        case '1':
            if not product_list:
                print("Danh sách sản phẩm hiện tại đang trống")
            else:
                print("Danh sách sản phẩm hiện tại là:")

                for index, product in enumerate(product_list,start=1):
                    if product['quantity'] == 0:
                        status = 'Hết hàng'
                    elif product['quantity'] <= 5:
                        status = ("Sắp hết hàng")
                    else:
                        status = ("Còn hàng")

                    print(
                            f"{index}. "
                            f"{product['product_id']} | "
                            f"{product['product_name']} | "
                            f"Giá: {product['price']} | "
                            f"Tồn: {product['quantity']} | "
                            f"Đã bán: {product['sold']} | "
                            f"Tình trạng: {status}"
                        )   
        case '2':
            sell_id = input('Nhập mã sản phẩm khách muốn mua: ').strip().upper()

            for product in product_list:
                if product['product_id'] == sell_id:
                    sell_quantity = input('Nhập số lượng muốn mua: ').strip()

                    if not sell_quantity.isdigit():
                        print('SỐ lượng sản phẩm phải là số nguyên dương')
                        break
                    elif int(sell_quantity) > product['quantity']:
                        print("Số lượng mua vượt quá số lượng tồn kho")
                        break
                    elif int(sell_quantity) <= 0:
                        print("Số lượng mua không hợp lệ")
                        break
                    else:
                        product['quantity'] -= int(sell_quantity)
                        product['sold'] += int(sell_quantity)
                        total_money = int(sell_quantity) * product['price']

                        print(f'Số tiền khách cần thanh toán: {total_money}')
                        break
            else:
                print("Không tìm thấy sản phẩm")
        
        case '3':
            add_id = input('Nhập mã sản phẩm cần cập nhật thêm: ').strip().upper()

            for product in product_list:
                if product['product_id'] == add_id:
                    update_quantity = input("Nhập số lượng sản phẩm muốn thêm: ").strip()

                    if not update_quantity.isdigit():
                        print('Số lượng phải là số nguyên dương')
                        break
                    elif int(update_quantity) <= 0:
                        print('Số lượng nhập kho không hợp lệ')
                        break
                    else:
                        product['quantity'] += int(update_quantity)
                        print("Đã cập nhật sản phẩm thành công")
                        break
            else:
                print("Không tìm thấy sản phẩm")

        case '4':
            if all(p['sold'] == 0 for p in product_list):
                print("Chưa có sản phẩm nào được bán")
            else:
                best_product = max(product_list, key=lambda p: p['sold'])
                total_revenue = 0
                print('===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====')

                for index, product in enumerate(product_list, start=1):
                    revenue = product['sold'] * product['price']
                    total_revenue += revenue

                    print(
                        f"{index}. "
                        f"{product['product_name']} | "
                        f"Đã bán: {product['sold']} | "
                        f"Doanh thu: {revenue}"
                    )
                print("Tổng doanh thu cửa hàng")
                print(f"Sản phẩm được bán nhiều nhất: {best_product['product_id']} - {best_product['product_name']}")
        case '5':
            print('Đang thoát chương trình')
            break
        
        case _:
            print('Lựa chọn không hợp lệ')