import csv
import os


def tinh_diem_tb(diem1, diem2):
    return (diem1 + diem2) / 2


def xep_loai(diem_tb):
    if diem_tb >= 8:
        return "Gioi"
    elif diem_tb >= 6.5:
        return "Kha"
    elif diem_tb >= 5:
        return "Trung binh"
    else:
        return "Yeu"


def doc_danh_sach_sv(duong_dan_csv="data/sinhvien.csv"):
    danh_sach = []
    with open(duong_dan_csv, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for dong in reader:
            ma = dong["ma_sv"].strip()
            ten = dong["ho_ten"].strip()
            diem1 = float(dong["diem_python"])
            diem2 = float(dong["diem_cSDL"])

            diem_tb = tinh_diem_tb(diem1, diem2)
            loai = xep_loai(diem_tb)

            danh_sach.append([ma, ten, diem_tb, loai])
    return danh_sach


def tim_sv_diem_cao_nhat(danh_sach):
    if not danh_sach:
        return None
    diem_cao_nhat = danh_sach[0]
    for sv in danh_sach:
        if sv[2] > diem_cao_nhat[2]:
            diem_cao_nhat = sv
    return diem_cao_nhat


def ghi_ket_qua(danh_sach, cao_nhat, duong_dan_out="result/ketqua.txt"):
    os.makedirs(os.path.dirname(duong_dan_out), exist_ok=True)
    lines = ["Danh sach sinh vien:"]
    for sv in danh_sach:
        lines.append(f"{sv[0]} | {sv[1]} | Diem TB: {round(sv[2], 2)} | Xep loai: {sv[3]}")

    lines.append("")
    lines.append("Sinh vien co diem trung bình cao nhat:")
    if cao_nhat is not None:
        lines.append(f"{cao_nhat[0]} | {cao_nhat[1]} | Diem TB: {round(cao_nhat[2], 2)} | Xep loai: {cao_nhat[3]}")

    noi_dung = "\n".join(lines) + "\n"
    with open(duong_dan_out, "w", encoding="utf-8") as file:
        file.write(noi_dung)

    print(noi_dung, end="")


def main():
    danh_sach = doc_danh_sach_sv("data/sinhvien.csv")
    cao_nhat = tim_sv_diem_cao_nhat(danh_sach)
    ghi_ket_qua(danh_sach, cao_nhat, "result/ketqua.txt")


if __name__ == "__main__":
    main()
