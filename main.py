def menu() -> None:
    print("=== MÁY TÍNH TIỀN ===")
    print("1. Tính tổng tiền")
    print("0. Thoát")

    choice: str = input("Chọn: ")

    if choice == "1":
        try:
            gia: float = float(input("Giá sản phẩm: "))
            so_luong: int = int(input("Số lượng: "))
            print(f"✅ Tổng tiền: {gia * so_luong:,.0f} VNĐ")
        except ValueError:
            print("❌ Lỗi: Chỉ được nhập số!")
    elif choice == "0":
        print("Tạm biệt!")
    else:
        print("Lựa chọn không hợp lệ!")


menu()
