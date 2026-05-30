product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]


while True:
    print("\n===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật sản phẩm")
    print("4. Xóa sản phẩm")
    print("5. Thoát")

    choice = input("Nhập lựa chọn: ")

    match choice:

        case "1":
            if len(product_list) == 0:
                print("Danh sách sản phẩm hiện đang trống.")
            else:
                print("Danh sách sản phẩm:")
                i = 1
                for p in product_list:
                    print(f"{i}. {p['product_id']} | {p['product_name']} | {p['price']} | {p['quantity']}")
                    i += 1

        case "2":
            product_id = input("Nhập mã: ").strip().upper()

            exists = False
            for p in product_list:
                if p["product_id"] == product_id:
                    exists = True
                    break

            if exists:
                print("Mã sản phẩm bị trùng")
                continue

            name = input("Nhập tên: ")
            price = input("Nhập giá: ")
            quantity = input("Nhập số lượng: ")

            if not price.isdigit() or not quantity.isdigit():
                print("Giá/Số lượng không hợp lệ")
                continue

            price = int(price)
            quantity = int(quantity)

            if price <= 0 or quantity <= 0:
                print("Giá/Số lượng không hợp lệ")
                continue

            product_list.append({
                "product_id": product_id,
                "product_name": name,
                "price": price,
                "quantity": quantity
            })

            print("Thêm thành công")

        case "3":
            product_id = input("Nhập mã cần sửa: ").strip().upper()

            found = False
            for p in product_list:
                if p["product_id"] == product_id:
                    found = True

                    name = input("Tên mới: ")
                    price = input("Giá mới: ")
                    quantity = input("SL mới: ")

                    if not price.isdigit() or not quantity.isdigit():
                        print("Giá/Số lượng không hợp lệ")
                        break

                    price = int(price)
                    quantity = int(quantity)

                    if price <= 0 or quantity <= 0:
                        print("Giá/Số lượng không hợp lệ")
                        break

                    p["product_name"] = name
                    p["price"] = price
                    p["quantity"] = quantity

                    print("Cập nhật thành công")
                    break

            if not found:
                print("Không tìm thấy sản phẩm!")

        case "4":
            product_id = input("Nhập mã cần xóa: ").strip().upper()

            found = False
            for p in product_list:
                if p["product_id"] == product_id:
                    product_list.remove(p)
                    found = True
                    print("Xóa thành công")
                    break

            if not found:
                print("Không tìm thấy sản phẩm!")

        case "5":
            print("Thoát chương trình.")
            break

        case _:
            print("Lựa chọn không hợp lệ!")







