GIA_TRANG = 2000
TRANG_TOI_DA = 20
giay_con = 30

hang_doi = []  # mỗi lệnh in: {"ma_sv": ..., "so_trang": ...}, theo thứ tự gửi


def gui_lenh_in(ma_sv, so_trang):
    if not 1 <= so_trang <= TRANG_TOI_DA:
        return False

    for lenh in hang_doi:
        if lenh["ma_sv"] == ma_sv:
            return False

    hang_doi.append({"ma_sv": ma_sv, "so_trang": so_trang})
    return True


def xem_hang_doi():
    tong_so_trang = 0
    for stt, lenh in enumerate(hang_doi, start=1):
        print(f"{stt}. {lenh['ma_sv']} - {lenh['so_trang']} trang")
        tong_so_trang += lenh["so_trang"]
    return tong_so_trang


def in_tiep():
    global giay_con

    if not hang_doi:
        return -1

    if giay_con < hang_doi[0]["so_trang"]:
        return -1

    lenh = hang_doi.pop(0)
    giay_con -= lenh["so_trang"]
    return lenh["so_trang"] * GIA_TRANG


if __name__ == "__main__":
    print("Hàng đợi in phòng máy")
