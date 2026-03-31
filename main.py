gio_hang: list = []  
def nhap_so_tien(thong_bao: str) -> float:
    """
    Hàm nhập số tiền từ người dùng.
    Bắt lỗi ValueError nếu người dùng nhập chữ thay vì số.
    Trả về float khi nhập đúng.
    """
    while True:
        try:
            gia_tri: float = float(input(thong_bao))
            if gia_tri <= 0:
                print("  ⚠ Giá trị phải lớn hơn 0. Vui lòng nhập lại.\n")
                continue
            return gia_tri
        except ValueError:
            # Đây là phần bắt lỗi quan trọng nhất của bài
            print("  ❌ Lỗi: Vui lòng nhập SỐ, không nhập chữ!\n")


def nhap_so_nguyen(thong_bao: str) -> int:
    """
    Hàm nhập số nguyên từ người dùng.
    Bắt lỗi ValueError nếu người dùng nhập chữ thay vì số.
    Trả về int khi nhập đúng.
    """
    while True:
        try:
            gia_tri: int = int(input(thong_bao))
            if gia_tri <= 0:
                print("  ⚠ Số lượng phải lớn hơn 0. Vui lòng nhập lại.\n")
                continue
            return gia_tri
        except ValueError:
            print("  ❌ Lỗi: Vui lòng nhập SỐ NGUYÊN, không nhập chữ!\n")


def them_mon_hang() -> None:
    """Thêm một món hàng vào giỏ hàng."""
    print("\n--- THÊM MÓN HÀNG ---")

    ten: str = input("Tên món hàng: ").strip()
    if not ten:
        print("  ⚠ Tên món hàng không được để trống!\n")
        return

    gia: float = nhap_so_tien("Giá tiền (VNĐ): ")
    so_luong: int = nhap_so_nguyen("Số lượng: ")

    mon_hang: dict = {
        "ten": ten,
        "gia": gia,
        "so_luong": so_luong,
        "thanh_tien": gia * so_luong,
    }

    gio_hang.append(mon_hang)
    print(f"\n  ✅ Đã thêm: {ten} x{so_luong} = {gia * so_luong:,.0f}đ\n")


def xem_gio_hang() -> None:
    """Hiển thị toàn bộ giỏ hàng."""
    print("\n--- GIỎ HÀNG ---")

    if not gio_hang:
        print("  (Giỏ hàng đang trống)\n")
        return

    print(f"  {'STT':<5} {'Tên món':<20} {'Đơn giá':>12} {'SL':>5} {'Thành tiền':>15}")
    print("  " + "-" * 60)

    for i, mon in enumerate(gio_hang, start=1):
        print(
            f"  {i:<5} {mon['ten']:<20} "
            f"{mon['gia']:>12,.0f}đ "
            f"{mon['so_luong']:>5} "
            f"{mon['thanh_tien']:>14,.0f}đ"
        )
    print()


def tinh_tong_tien() -> None:
    """Tính và hiển thị tổng tiền cần thanh toán."""
    print("\n--- THANH TOÁN ---")

    if not gio_hang:
        print("  ⚠ Giỏ hàng đang trống, không có gì để tính!\n")
        return

    xem_gio_hang()

    tong: float = sum(mon["thanh_tien"] for mon in gio_hang)
    print(f"  {'TỔNG CỘNG:':<40} {tong:>15,.0f}đ")
    print("  " + "=" * 57)

    # Hỏi số tiền khách đưa -> cũng bắt ValueError ở đây
    tien_khach: float = nhap_so_tien("\n  Khách đưa (VNĐ): ")

    if tien_khach < tong:
        print(f"  ❌ Không đủ tiền! Còn thiếu: {tong - tien_khach:,.0f}đ\n")
    else:
        tien_thua: float = tien_khach - tong
        print(f"  ✅ Tiền thừa trả lại: {tien_thua:,.0f}đ\n")

    # Hỏi có muốn xóa giỏ sau khi thanh toán không
    lua_chon: str = input("  Xóa giỏ hàng sau thanh toán? (c/k): ").strip().lower()
    if lua_chon == "c":
        gio_hang.clear()
        print("  🗑  Đã xóa giỏ hàng.\n")


def hien_menu() -> None:
    """In menu ra màn hình."""
    print("=" * 40)
    print("     🧾  MÁY TÍNH TIỀN ĐƠN GIẢN")
    print("=" * 40)
    print("  1. Thêm món hàng")
    print("  2. Xem giỏ hàng")
    print("  3. Tính tiền & thanh toán")
    print("  4. Thoát")
    print("-" * 40)


# ============================================================
# VÒNG LẶP CHÍNH
# ============================================================

def main() -> None:
    """Hàm chính - vòng lặp điều khiển menu."""
    print("\nChào mừng đến với Clean Food Python! 🥗")

    while True:
        hien_menu()

        lua_chon: str = input("  Chọn chức năng (1-4): ").strip()

        if lua_chon == "1":
            them_mon_hang()
        elif lua_chon == "2":
            xem_gio_hang()
        elif lua_chon == "3":
            tinh_tong_tien()
        elif lua_chon == "4":
            print("\n  👋 Tạm biệt! Hẹn gặp lại.\n")
            break
        else:
            print("\n  ⚠ Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 4.\n")

if __name__ == "__main__":
    main()