# Phân tích Input / Output

# Input:
# - Tên shop (string)
# - Tên sản phẩm (string)
# - Mô tả sản phẩm (string)
# - Danh mục sản phẩm (string)
# - Danh sách từ khóa (string)
# - Mã giảm giá (string)
# - Từ khóa tìm kiếm và thay thế (string)
# - Lựa chọn menu (int)

# Output:
# - Thông tin sản phẩm sau khi chuẩn hóa
# - Độ dài mô tả sản phẩm
# - Số lượng từ khóa
# - Kết quả chuẩn hóa tên shop
# - Kết quả kiểm tra mã giảm giá
# - Kết quả thay thế từ khóa
# - Thông báo lỗi nếu dữ liệu không hợp lệ

# Giải pháp:
# - Dùng while True để tạo menu chạy liên tục
# - Dùng if elif else xử lý chức năng
# - Dùng:
#   strip(), lower(), upper(), title()
#   split(), replace(), count()
#   isalnum(), startswith()
# - Kiểm tra dữ liệu hợp lệ trước khi xử lý

# Thuật toán:
# 1. Hiển thị menu
# 2. Nhập lựa chọn
# 3. Xử lý theo từng chức năng
# 4. Nếu dữ liệu sai thì báo lỗi
# 5. Lặp menu đến khi chọn thoát

shop_name = ""
product_name = ""
product_description = ""
product_category = ""
keyword_list = []
discount_code_list = []

while True:
    print("""
===== HỆ THỐNG QUẢN LÝ THÔNG TIN SẢN PHẨM =====
1. Nhập dữ liệu sản phẩm và xem báo cáo
2. Chuẩn hóa tên shop
3. Kiểm tra mã giảm giá hợp lệ
4. Tìm kiếm và thay thế từ khóa
5. Thoát chương trình
""")

    choice = input("Nhập lựa chọn của bạn: ").strip()

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ")
        continue

    choice = int(choice)

    if choice == 1:

        shop_name = input("Nhập tên shop: ").strip()

        if shop_name == "":
            print("Tên shop không được bỏ trống")
            continue

        product_name = input("Nhập tên sản phẩm: ").strip().title()

        product_description = input("Nhập mô tả sản phẩm: ").strip()

        if product_description == "":
            print("Mô tả sản phẩm không được rỗng")
            continue

        product_category = input("Nhập danh mục sản phẩm: ").strip().lower()

        raw_keywords = input("Nhập danh sách từ khóa cách nhau bởi dấu phẩy: ").strip()

        keyword_list = []

        keywords = raw_keywords.split(",")

        for keyword in keywords:
            clean_keyword = keyword.strip()

            if clean_keyword != "":
                keyword_list.append(clean_keyword)

        print("\n===== BÁO CÁO SẢN PHẨM =====")
        print("Tên shop:", shop_name)
        print("Tên sản phẩm:", product_name)
        print("Mô tả sản phẩm:", product_description)
        print("Độ dài mô tả:", len(product_description))
        print("Danh mục:", product_category)
        print("Danh sách từ khóa:", keyword_list)
        print("Số lượng từ khóa:", len(keyword_list))
        print("Mô tả chữ thường:", product_description.lower())
        print("Mô tả chữ hoa:", product_description.upper())

    elif choice == 2:

        raw_shop_name = input("Nhập tên shop cần chuẩn hóa: ").strip()

        if raw_shop_name == "":
            print("Tên shop không được bỏ trống")
            continue

        normalized_shop = raw_shop_name.lower()

        normalized_shop = normalized_shop.split()

        normalized_shop = "-".join(normalized_shop)

        if not normalized_shop.startswith("shop-"):
            normalized_shop = "shop-" + normalized_shop

        print("Tên shop ban đầu:", raw_shop_name)
        print("Tên shop chuẩn hóa:", normalized_shop)

    elif choice == 3:

        discount_code = input("Nhập mã giảm giá: ").strip()

        if discount_code == "":
            print("Mã giảm giá không được rỗng")

        elif " " in discount_code:
            print("Mã giảm giá không được chứa khoảng trắng")

        elif len(discount_code) < 6 or len(discount_code) > 12:
            print("Mã giảm giá phải từ 6 đến 12 ký tự")

        elif discount_code != discount_code.upper():
            print("Mã giảm giá phải viết hoa toàn bộ")

        elif not discount_code.startswith("SALE"):
            print("Mã giảm giá phải bắt đầu bằng SALE")

        elif not discount_code.isalnum():
            print("Mã giảm giá chỉ được chứa chữ và số")

        else:
            print("Mã giảm giá hợp lệ")

            discount_code_list.append(discount_code)

            print("Danh sách mã giảm giá:", discount_code_list)

    elif choice == 4:

        if product_description == "":
            print("Chưa có mô tả sản phẩm")
            continue

        old_keyword = input("Nhập từ khóa cần tìm: ").strip()

        new_keyword = input("Nhập từ khóa thay thế: ").strip()

      
        if old_keyword in product_description:

            keyword_count = product_description.count(old_keyword)

            updated_description = product_description.replace(old_keyword, new_keyword)

            print("Số lần xuất hiện của từ khóa:", keyword_count)

            print("Mô tả sau khi thay thế:")
            print(updated_description)

            product_description = updated_description

        else:
            print("Không tìm thấy từ khóa cần tìm")

    # Chức năng 5
    elif choice == 5:

        print("Thoát chương trình")
        break

    # Menu sai
    else:
        print("Lựa chọn không hợp lệ")