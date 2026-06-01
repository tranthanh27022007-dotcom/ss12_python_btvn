""" 
    Hệ thống quản lí nhà hàng
Input:
    + Cho dl giỏ hàng
    + id từng sản phẩm
    + tên sảm phẩm
    + số lượng
    + đơn giá
out put:
DUTPUT: kết quả
1. Xem chi tiết giỏ hàng
+ Xem thong tin tung san pham trong gio hàng
2. Thêm sản phẩm vao gio hàng
+ Nhập mã sản phẩm:
TH1: mã sản pham đa ton tại: thì nhap so lưong đe cong don
( kiem tra nguoi khong dung so, so am)
TH2: mã sản phẩm không tồn tại:
cho nhap ten, so luong, gia, (kiem tra so lượng, gia : thoa man
điều kiện không âm ... )
3. Cập nhật so lượng sản phẩm
-Nhập mã sản phẩm
+ Nếu đa ton tại thì nhập số lượng mới: kiem tra du lieu roi cập nhat
+ Nếu không ton tại thì thông báo
4.Xóa sản phẩm trong giỏ hàng
-Nhập mã sản phẩm
+ Nếu đa ton tại thì xóa sản phẩm đó trong giỏ hàng
+ Nếu không ton tại thì thông báo
5. thoát
 """
cart_items = [
{
"id": "P001",
"name": "Dien thoai iPhone 15",
"number": 1,
"price": 25000000
},
{
"id": "P002",
"name": "Op lung Silicon",
"number": 2,
"price": 150000
}
]
while True:
    print (""" 
    1. Xem chi tiết giỏ hàng và tính tổng tiền
    2. Thêm sản phẩm mới và công dồn số lượng
    3. Cập nhật số lượng của 1 sản phẩm
    4. Xóa sản phẩm khỏi giỏ hàng
    5. Thoát
 """)
    choice = input("Nhập vào lựa chọn của bạn: ")
    if choice == '1':
        sum = 0
        for item in cart_items:
            print(f"Tên sản phẩm:_{item['name']}, Số lượng: {item['number']}, Đơn giá: {item['price']}")
            sum += item['number'] * item['price']
        print("Tổng tiền là: ", sum)

    elif choice == '2':
        new_id = input("Nhập mã sản phẩm: ")
    found = False
    for item in cart_items:
        if item['id'] == new_id:
            found = True
            while True:
                try:
                    add_number = int(input("Sản phẩm đã tồn tại, nhập số lượng thêm: "))
                    if add_number > 0:
                        item['number'] += add_number
                        print("Cộng dồn số lượng thành công!")
                        break
                    else:
                        print("Số lượng phải > 0")
                except:
                    print("Vui lòng nhập số")
            break
    if not found:
        new_name = input("Nhập tên sản phẩm: ")
        while True:
            try:
                new_number = int(input("Nhập số lượng: "))
                if new_number > 0:
                    break
                print("Số lượng phải > 0")
            except:
                print("Vui lòng nhập số")
        while True:
            try:
                new_price = int(input("Nhập đơn giá: "))
                if new_price > 0:
                    break
                print("Giá phải > 0")
            except:
                print("Vui lòng nhập số")
        cart_items.append({
            "id": new_id,
            "name": new_name,
            "number": new_number,
            "price": new_price
        })
        print("Thêm sản phẩm thành công!")
    elif choice == '3':
        update_id = input("Nhập mã sản phẩm: ")
    found = False
    for item in cart_items:
        if item['id'] == update_id:
            found = True

            while True:
                try:
                    new_number = int(input("Nhập số lượng mới: "))
                    if new_number > 0:
                        item['number'] = new_number
                        print("Cập nhật thành công!")
                        break
                    else:
                        print("Số lượng phải > 0")
                except:
                    print("Vui lòng nhập số")

            break

    if not found:
        print("Không tìm thấy sản phẩm!")
    elif choice == '3':
        update_id = input("Nhập mã sản phẩm: ")

    found = False

    for item in cart_items:
        if item['id'] == update_id:
            found = True

            while True:
                try:
                    new_number = int(input("Nhập số lượng mới: "))
                    if new_number > 0:
                        item['number'] = new_number
                        print("Cập nhật thành công!")
                        break
                    else:
                        print("Số lượng phải > 0")
                except:
                    print("Vui lòng nhập số")

            break

    if not found:
        print("Không tìm thấy sản phẩm!")
    elif choice == '4':
        delete_id = input("Nhập mã sản phẩm cần xóa: ")

    found = False

    for item in cart_items:
        if item['id'] == delete_id:
            cart_items.remove(item)
            found = True
            print("Xóa thành công!")
            break

    if not found:
        print("Không tìm thấy sản phẩm!")
    elif choice == '5':
        print("Thoát chương trình!")
        break