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
    """Thêm món vào giỏ hàng hoặc cộng thêm số lượng nếu đã có."""
    thong_tin_mon = _tim_mon(ma_mon)
    if thong_tin_mon is None:
        return False

    gio_hang[ma_mon] = gio_hang.get(ma_mon, 0) + so_luong
    return True


def xem_gio_hang():
    pass


def thanh_toan(tien_khach_dua):
    pass


if __name__ == "__main__":
    print("Đặt món căng tin")
