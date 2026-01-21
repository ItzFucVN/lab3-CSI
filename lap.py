
def tinh_tra_gop(gia_tri_may, so_thang, lai_suat):
    goc_hang_thang = gia_tri_may / so_thang
    du_no = gia_tri_may
    tong_tien_tra = 0

    print("=== LỊCH TRẢ GÓP ===")
    print("Tháng | Tiền gốc | Tiền lãi | Tổng trả | Dư nợ còn lại")

    for thang in range(1, so_thang + 1):
        tien_lai = du_no * (lai_suat / 100)
        tien_tra = goc_hang_thang + tien_lai
        du_no -= goc_hang_thang
        tong_tien_tra += tien_tra

        print(f"{thang:5} | {goc_hang_thang:9.0f} | {tien_lai:9.0f} | {tien_tra:9.0f} | {du_no:14.0f}")

    return tong_tien_tra


def tinh_khau_hao(gia_tri_may, so_thang):
    gia_tri = gia_tri_may
    for _ in range(so_thang):
        gia_tri -= gia_tri * 0.03
    return gia_tri


def quan_ly_no_ban_be():
    n = int(input("Nhập số lượng bạn đang nợ: "))
    ds = []

    for i in range(n):
        ten = input(f"Nhập tên người thứ {i+1}: ")
        so_tien = int(input("Số tiền nợ: "))
        ds.append([ten, so_tien])

    for i in range(n - 1):
        for j in range(n - 1 - i):
            if ds[j][1] < ds[j + 1][1]:
                ds[j], ds[j + 1] = ds[j + 1], ds[j]

    print("=== DANH SÁCH CHỦ NỢ ===")
    for ten, tien in ds:
        if tien > 200000:
            muc_do = "Báo động đỏ (Trốn ngay)"
        else:
            muc_do = "An toàn (Có thể từ từ)"
        print(f"{ten}: {tien} VND → {muc_do}")

    tong_no = sum([x[1] for x in ds])
    return tong_no


def main():
    gia_tri_may = int(input("Nhập giá trị laptop: "))
    so_thang = int(input("Nhập số tháng trả góp: "))
    lai_suat = float(input("Nhập lãi suất %/tháng: "))
    thu_nhap = int(input("Nhập thu nhập hàng tháng: "))

    tong_tien_tra = tinh_tra_gop(gia_tri_may, so_thang, lai_suat)
    gia_tri_con_lai = tinh_khau_hao(gia_tri_may, so_thang)
    tong_no_ban_be = quan_ly_no_ban_be()

    print("=== TỔNG KẾT ===")
    print("Tổng tiền thực tế đã trả góp:", int(tong_tien_tra))
    print("Giá trị máy còn lại sau khấu hao:", int(gia_tri_con_lai))
    print("Lỗ tài chính:", int(tong_tien_tra - gia_tri_con_lai))

    tien_tra_thang = gia_tri_may / so_thang
    if (tien_tra_thang + tong_no_ban_be) > (0.5 * thu_nhap):
        print("Bạn nên học cách chế biến 101 món từ mì tôm")


main()
