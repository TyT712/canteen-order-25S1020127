PHI_DONG_GOI = 8000

mon = [
    {"ma": "M01", "ten": "Bánh mì", "gia": 15000, "con_lai": 10},
    {"ma": "M02", "ten": "Cơm gà", "gia": 35000, "con_lai": 5},
    {"ma": "M03", "ten": "Trà đá", "gia": 5000, "con_lai": 20},
]

gio_hang = {}  # mã món -> số lượng trong giỏ


def _tim_mon(ma_mon):
    for item in mon:
        if item["ma"] == ma_mon:
            return item
    return None


def them_vao_gio(ma_mon, so_luong):
    if so_luong <= 0:
        return False

    mon_tim_thay = _tim_mon(ma_mon)
    if mon_tim_thay is None:
        return False

    so_luong_moi = gio_hang.get(ma_mon, 0) + so_luong
    if so_luong_moi > mon_tim_thay["con_lai"]:
        return False

    gio_hang[ma_mon] = so_luong_moi
    return True


def xem_gio_hang():
    if not gio_hang:
        print("Giỏ hàng trống")
        return 0

    tong_tien = 0
    for ma_mon, so_luong in gio_hang.items():
        mon_tim_thay = _tim_mon(ma_mon)
        if mon_tim_thay is None:
            continue
        thanh_tien = mon_tim_thay["gia"] * so_luong
        tong_tien += thanh_tien
        print(f"{mon_tim_thay['ten']} - Số lượng: {so_luong} - Thành tiền: {thanh_tien} đồng")

    print(f"Tổng tiền các món: {tong_tien} đồng")
    return tong_tien


def thanh_toan(tien_khach_dua):
    if not gio_hang:
        return -1

    tong_tien_mon = 0
    for ma_mon, so_luong in gio_hang.items():
        mon_tim_thay = _tim_mon(ma_mon)
        if mon_tim_thay is not None:
            tong_tien_mon += mon_tim_thay["gia"] * so_luong

    tong_phai_tra = tong_tien_mon + PHI_DONG_GOI
    if tien_khach_dua < tong_phai_tra:
        return -1

    for ma_mon, so_luong in gio_hang.items():
        mon_tim_thay = _tim_mon(ma_mon)
        if mon_tim_thay is not None:
            mon_tim_thay["con_lai"] -= so_luong

    gio_hang.clear()
    return tien_khach_dua - tong_phai_tra


if __name__ == "__main__":
    print("Đặt món căng tin")
