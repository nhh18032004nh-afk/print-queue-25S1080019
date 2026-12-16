# Hàng đợi in phòng máy

Bài kiểm tra thực hành Công nghệ phần mềm - Đề số 5.

## Thông tin sinh viên

- Họ tên: Nguyễn Hữu Huy
- MSSV: 25S1080019
- Lớp: Tin 2H

## Chạy chương trình

Yêu cầu Python 3. Mở terminal tại thư mục dự án và chạy:

```cmd
python app.py
```

Lệnh trên hiển thị `Hàng đợi in phòng máy`. Các chức năng được cung cấp
qua ba hàm trong `app.py`, chưa có menu nhập liệu.

## Cấu hình ban đầu

- File chương trình: `app.py`.
- Giá in mỗi trang: `GIA_TRANG = 2000`, tính theo `200 × (9 + 1)`.
- Số trang tối đa mỗi lệnh: `TRANG_TOI_DA = 20`.
- Số tờ giấy ban đầu: `giay_con = 30`.
- Hàng đợi ban đầu rỗng.

## Chức năng đã hoàn thành

- `gui_lenh_in(ma_sv, so_trang)`: thêm lệnh hợp lệ vào cuối hàng đợi và trả về
  `True`; trả về `False` nếu số trang ngoài khoảng 1 đến 20 hoặc sinh viên
  đã có lệnh đang chờ.
- `xem_hang_doi()`: hiển thị số thứ tự từ 1, mã sinh viên và số trang của
  từng lệnh theo thứ tự gửi; trả về tổng số trang chờ, hoặc `0` khi hàng đợi rỗng.
- `in_tiep()`: xử lý lệnh đầu tiên, bỏ lệnh đã in khỏi hàng đợi, trừ giấy và
  trả về tiền in. Nếu hàng đợi rỗng hoặc thiếu giấy cho lệnh đầu tiên, trả về
  `-1` và giữ nguyên hàng đợi cùng số giấy còn lại.

## Ví dụ sử dụng

Mở Python bằng lệnh `python` tại thư mục dự án, rồi nhập:

```python
import app

app.gui_lenh_in("25S1080019", 3)  # True
app.xem_hang_doi()  # In: 1. 25S1080019 - 3 trang; trả về 3
app.in_tiep()  # 6000
app.giay_con  # 27
```
