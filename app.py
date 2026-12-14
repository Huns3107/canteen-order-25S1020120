PHI_DONG_GOI = 1000

mon = [
    {"ma": "M01", "ten": "Bánh mì", "gia": 15000, "con_lai": 10},
    {"ma": "M02", "ten": "Cơm gà", "gia": 35000, "con_lai": 5},
    {"ma": "M03", "ten": "Trà đá", "gia": 5000, "con_lai": 20},
]

gio_hang = {}  # mã món -> số lượng trong giỏ


def _tim_mon(ma_mon):
    """Tìm và trả về thông tin món theo mã món, hoặc None nếu không tồn tại."""
    for item in mon:
        if item["ma"] == ma_mon:
            return item
    return None


def them_vao_gio(ma_mon, so_luong):
    """Thêm món vào giỏ hàng nếu món tồn tại và không vượt quá số còn lại."""
    if so_luong <= 0:
        return False

    thong_tin_mon = _tim_mon(ma_mon)
    if thong_tin_mon is None:
        return False

    so_luong_moi = gio_hang.get(ma_mon, 0) + so_luong
    if so_luong_moi > thong_tin_mon["con_lai"]:
        return False

    gio_hang[ma_mon] = so_luong_moi
    return True


def xem_gio_hang():
    """Hiển thị các món trong giỏ hàng và trả về tổng tiền (chưa gồm phí đóng gói)."""
    if not gio_hang:
        print("Giỏ hàng trống.")
        return 0

    tong_tien = 0
    for ma_mon, so_luong in gio_hang.items():
        thong_tin_mon = _tim_mon(ma_mon)
        if thong_tin_mon is None:
            continue
        thanh_tien = thong_tin_mon["gia"] * so_luong
        print(f"{thong_tin_mon['ten']} - SL: {so_luong} - Thành tiền: {thanh_tien}đ")
        tong_tien += thanh_tien

    return tong_tien


def _tinh_tong_tien_gio():
    """Tính tổng tiền các món hiện có trong giỏ hàng (chưa gồm phí đóng gói)."""
    tong_tien = 0
    for ma_mon, so_luong in gio_hang.items():
        thong_tin_mon = _tim_mon(ma_mon)
        if thong_tin_mon is not None:
            tong_tien += thong_tin_mon["gia"] * so_luong
    return tong_tien


def thanh_toan(tien_khach_dua):
    """Thanh toán giỏ hàng gồm phí đóng gói; trả về tiền thừa hoặc -1 nếu thất bại."""
    if not gio_hang:
        return -1

    so_tien_phai_tra = _tinh_tong_tien_gio() + PHI_DONG_GOI
    if tien_khach_dua < so_tien_phai_tra:
        return -1

    for ma_mon, so_luong in gio_hang.items():
        thong_tin_mon = _tim_mon(ma_mon)
        if thong_tin_mon is not None:
            thong_tin_mon["con_lai"] -= so_luong

    gio_hang.clear()
    return tien_khach_dua - so_tien_phai_tra


if __name__ == "__main__":
    print("Đặt món căng tin")
    them_vao_gio("M01", 2)
    them_vao_gio("M03", 1)
    tong_tien = xem_gio_hang()
    print(f"Tổng tiền món: {tong_tien}đ (Phí đóng gói: {PHI_DONG_GOI}đ)")
    tien_thua = thanh_toan(50000)
    print(f"Tiền thừa: {tien_thua}đ")
