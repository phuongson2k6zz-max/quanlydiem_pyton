import os
import sys

# Thêm thư mục gốc dự án vào sys.path để import src.main
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from src.main import tinh_diem_tb, xep_loai, tim_sv_diem_cao_nhat

assert tinh_diem_tb(8, 7) == 7.5
assert tinh_diem_tb(9.0, 9.5) == 9.25
assert xep_loai(8.5) == "Gioi"
assert xep_loai(7.0) == "Kha"
assert xep_loai(5.5) == "Trung binh"
assert xep_loai(4.0) == "Yeu"

ds_mau = [
    ["SV01", "Nguyen An", 7.75, "Kha"],
    ["SV03", "Le Chi", 9.25, "Gioi"],
]
assert tim_sv_diem_cao_nhat(ds_mau)[0] == "SV03"

print("Tat ca phep kiem tra deu thanh cong!")
