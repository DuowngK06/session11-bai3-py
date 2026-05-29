
product_list = [

 ]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật thông tin sản phẩm")
    print("4. Xóa sản phẩm theo mã")
    print("5. Thoát chương trình")
    
    choice = input("Nhập lựa chọn của bạn (1-5): ")
    
    if choice == "1":
        print("\n--- DANH SÁCH SẢN PHẨM ---")
        if  len(product_list) == 0:
            print("Danh sách sản phẩm trống!")
        else:
            for i in range(len(product_list)):
                product = product_list[i]
              
                print(f"{i + 1}. Mã: {product[0]} | Tên: {product[1]} | Giá: {product[2]} VND | Số lượng: {product[3]}")
                
    elif choice == "2":
        print("\n--- THÊM SẢN PHẨM MỚI ---")
        ma_sp = input("Nhập mã sản phẩm: ")
        ten_sp = input("Nhập tên sản phẩm: ")
        gia_ban = int(input("Nhập giá bán: "))
        so_luong = int(input("Nhập số lượng: "))
        
       
        new_product = (ma_sp, ten_sp, gia_ban, so_luong)
       
        product_list.append(new_product)
        print("Đã thêm sản phẩm thành công!")
        
    elif choice == "3":
        print("\n--- CẬP NHẬT THÔNG TIN SẢN PHẨM ---")
        ma_sp = input("Nhập mã sản phẩm cần cập nhật: ")
        
        found = False
        for i in range(len(product_list)):
            if product_list[i][0] == ma_sp:
                found = True
                print(f"Đang cập nhật sản phẩm: {product_list[i][1]}")
                
                ten_moi = input("Nhập tên mới: ")
                gia_moi = int(input("Nhập giá mới: "))
                so_luong_moi = int(input("Nhập số lượng mới: "))
                
                product_list[i] = (ma_sp, ten_moi, gia_moi, so_luong_moi)
                print("Đã cập nhật sản phẩm thành công!")
                break
                
        if not found:
            print("Không tìm thấy mã sản phẩm này!")
            
    elif choice == "4":
        print("\n--- XÓA SẢN PHẨM THEO MÃ ---")
        ma_sp = input("Nhập mã sản phẩm cần xóa: ")
        
        found = False
        for i in range(len(product_list)):
            if product_list[i][0] == ma_sp:
              
                product_list.pop(i)
                found = True
                print("Đã xóa sản phẩm thành công!")
                break
                
        if not found:
            print("Không tìm thấy mã sản phẩm này!")
            
    elif choice == "5":
        print("Đang thoát chương trình... Tạm biệt!")
        break
        
    else:
        print("Lựa chọn không hợp lệ. Vui lòng chọn lại từ 1 đến 5!")
