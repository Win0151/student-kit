# Báo cáo nhóm 12: tìm lỗi, sửa lỗi và tái cấu trúc

**Môn:** CS434 — **Ngày:** 05/12/2026  
**Thành viên và vai trò:** Võ Nguyễn Trường Giang (Người kiểm thử); Đặng Thị Kiều Oanh (Người rà soát/ghi chép).  
**Người lập trình:** [Xác nhận người đảm nhiệm và việc đổi vai ở giai đoạn 4].

## 1. Nhật ký lỗi

| ID | Hàm | Triệu chứng và cách tái hiện | Nguyên nhân gốc | Loại | Mức độ | Phát hiện bằng | Trạng thái | Commit sửa |
|---|---|---|---|---|---|---|---|---|
| D1 | `calc_total` | R4: giá 500, không mã; 580 → 550 | `>` thay vì `>=` | Giá trị biên | Cao | Test nền | Đã sửa | `bcbbdad` |
| D2 | `cancel_order` | R6: shipped; True → False, giữ trạng thái | Chỉ loại trừ delivered | Luật trạng thái | Cao | Test nền | Đã sửa | `76387bb` |
| D3 | `paginate` | R8: range(10), trang 1, size 3; [3,4,5] → [0,1,2] | `page * size` | Lệch chỉ số | Trung bình | Test nền | Đã sửa | `5280764` |
| D4 | `calc_total` | R2: giá 30, FIXED50; 8 → 30 | Không chặn tiền sau giảm âm | Số học | Cao | Giá trị biên | Đã sửa | `d821a5f` |
| D5 | `calc_total` | R2: giá 100, INVALID; KeyError → 140 | Tra khóa không tồn tại | Đầu vào không hợp lệ | Cao | Rà soát, test mới | Đã sửa | `1d9d40b` |
| D6 | `calc_total` | R5: 19.99 × 3; 95.967 → 95.97 | Thiếu làm tròn cuối | Số học | Cao | Test số thực | Đã sửa | `cdaf3f9` |
| D7 | `Order` | R11: hai đơn mặc định hoặc cùng đầu vào dùng chung list; yêu cầu list riêng | `items=[]`, gán trực tiếp | Trạng thái dùng chung | Cao | Rà soát, test mới | Đã sửa | `db0c7e1` |
| D8 | `average_order_value` | R9: []; ZeroDivisionError → 0 | Chia cho len bằng 0 | Chia cho 0 | Cao | Test tập rỗng | Đã sửa | `8a4d304` |
| D9 | `find_orders_by_customer` | R7: ann trong Ann, Anna, ANN; [1,2,3] → [1,3] | `in` thay vì `==` | So khớp chuỗi | Trung bình | Lớp tương đương | Đã sửa | `3c6a749` |
| D10 | `load_orders` | R12: giả lập tệp JSON hợp lệ; stream.closed False → True | Không bảo đảm đóng tệp | Tài nguyên | Thấp | Rà soát, monkeypatch | Đã sửa | `7496aa1` |

Mỗi lỗi có test riêng `test_d1_...` đến `test_d10_...` trong `test_found_defects.py`, được commit trước khi sửa. Thứ tự sửa: D1, D2, D4–D8, D3, D9, D10 (ưu tiên mức Cao).

## 2. Nhật ký tái cấu trúc

| STT | Phép | Nơi áp dụng | Trước | Sau | Commit |
|---|---|---|---|---|---|
| 1 | Xóa mã chết | Import, calc_total | 2 import thừa, 1 dòng mã cũ | Xóa 3 dòng, 0 cảnh báo | `235c4dc` |
| 2 | Đổi tên | calc_total | t, i, s, x | amount, item, shipping, tax | `b357477` |
| 3 | Thay số ma thuật | calc_total | 5 số trực tiếp | 5 hằng số có tên | `820831a` |
| 4 | Tách hàm | calc_total | 17 dòng | 6 dòng, 3 hàm hỗ trợ | `cf32b15` |
| 5 | Hàm dựng sẵn | Tổng phụ, tìm kiếm, thống kê | Vòng lặp cộng/lọc | sum, list comprehension; 112 → 101 dòng | `9bc7b59` |
| 6 | f-string | invoice_text | Nối chuỗi bằng +, str() | f-string; hóa đơn không đổi | `a4c5b5e` |

Characterization test (`2e2eabe`) được commit trước RF01. Cả 6 phép đều giữ kết quả 21/21 test xanh.

## 3. Số liệu trước và sau

| Chỉ số | Trước | Sau |
|---|---:|---:|
| Số test (xanh / tổng) | 20/20 | 21/21 |
| Số lỗi tìm được / đã sửa | 10/10 | 10/10 |
| Số test mới viết (lũy kế) | 10 | 11 |
| Số dòng của orders.py | 99 | 101 |
| Số dòng của calc_total | 18 | 6 |
| Số cảnh báo pyflakes | 2 | 0 |
| Số hằng số ma thuật trong calc_total | 5 | 0 |
| Số tên biến/tham số một chữ cái khác nhau | 7 | 2 |

Mốc trước: `7496aa1` (sau sửa lỗi, trước characterization test); mốc sau: `a4c5b5e`. Không tính 0 và 1 là số ma thuật; tên một chữ cái trước: d, i, o, r, s, t, x; sau: d, o (đếm tên khác nhau).

Kiểm thử nền: 7/10 PASS; sau tìm lỗi: 7/20 PASS; sau sửa lỗi: 20/20 PASS; cuối: 21/21 PASS. File `test_orders.py` không thay đổi.

## 4. Câu hỏi làm rõ

Giá/số lượng âm và mã giảm giá sai kiểu có được phép không? JSON sai định dạng cần báo lỗi gì, và làm tròn đúng nửa xu theo quy tắc nào? Đề xuất thống nhất đặc tả trước khi bổ sung kiểm tra đầu vào và các test tương ứng.

## 5. Phản tư

1. **Kỹ thuật tìm lỗi:** Rà soát theo đặc tả kết hợp test mới phát hiện 7 lỗi ngoài test nền. D10 khó thấy qua kết quả nghiệp vụ nhưng được xác nhận bằng monkeypatch kiểm tra đóng tệp; không có lỗi nào chỉ được kết luận bằng đọc mã.
2. **Giới hạn của test nền:** Ca tìm Ann vẫn xanh nhưng chưa bắt lỗi khớp nhầm Anna. Test PASS chỉ xác nhận các tình huống đã kiểm tra, không chứng minh chương trình hết lỗi.
3. **Hồi quy:** Chưa ghi nhận bản sửa gây hồi quy trong các lần chạy. Test D1 và D6 bảo vệ các quy tắc tính tiền khi sửa cùng hàm; không có sự cố hồi quy thực tế để báo cáo.
4. **Hiệu quả tái cấu trúc:** RF04 giảm calc_total từ 17 xuống 6 dòng ngay tại bước tách hàm. Characterization test bảo đảm nội dung hóa đơn giữ nguyên khi đổi sang f-string.
5. **Thêm 30 phút:** Bổ sung test SAVE20, doanh thu loại đơn cancelled, sát ngưỡng vận chuyển và JSON lỗi. Làm rõ đầu vào chưa được đặc tả trước khi thay đổi nghiệp vụ.

## Minh chứng kiểm thử và lịch sử Git

**Kết quả cuối:** `python -m pytest -v`: 21 passed in 0.04s ([MC05](MinhChung/MC05.png)); kiểm tra `-q`: 21 passed in 0.02s. Pyflakes không cảnh báo; `git status` sạch trước khi tạo báo cáo.

Ảnh bổ sung: [MC01 – Test nền](MinhChung/MC01.png) · [MC02 – Pyflakes](MinhChung/MC02.png) · [MC03 – Tìm lỗi](MinhChung/MC03.png) · [MC04 – Sửa lỗi](MinhChung/MC04.png).

<details>
<summary>Lịch sử git log --oneline (28 commit đến hết tái cấu trúc)</summary>

```text
a4c5b5e refactor: su dung f-string cho hoa don
9bc7b59 refactor: su dung sum va bieu thuc sinh
cf32b15 refactor: tach ham tinh tong phu giam gia va van chuyen
820831a refactor: thay so ma thuat bang hang so
b357477 refactor: doi ten bien cho de hieu
235c4dc refactor: xoa ma chet va import thua
2e2eabe test: characterization test cho invoice_text
7496aa1 fix(D10): dam bao dong tep sau khi doc
3c6a749 fix(D9): so khop chinh xac ten khach hang
5280764 fix(D3): sua chi so bat dau phan trang
8a4d304 fix(D8): tra ve 0 khi danh sach don rong
db0c7e1 fix(D7): tao danh sach mat hang rieng cho moi don
cdaf3f9 fix(D6): lam tron tong tien hai chu so
1d9d40b fix(D5): xu ly ma giam gia khong hop le
d821a5f fix(D4): khong cho tien sau giam bi am
76387bb fix(D2): chi cho phep huy don new va paid
bcbbdad fix(D1): mien phi van chuyen khi dat dung 500
6dfb218 test(D10): kiem tra dong tep sau khi doc
b4a92b1 test(D9): kiem tra tim kiem ten chinh xac
47843f5 test(D8): kiem tra trung binh danh sach rong
3c378f7 test(D7): kiem tra danh sach mat hang doc lap
a16fcbd test(D6): kiem tra lam tron tong tien
d5ee185 test(D5): kiem tra ma giam gia khong hop le
80a8213 test(D4): kiem tra giam gia vuot tong phu
3da38e2 test(D3): kiem tra phan trang
12d76c0 test(D2): kiem tra huy don da gui
98c2d12 test(D1): kiem tra nguong mien phi van chuyen
696942c chore: mã xuất phát
```

</details>
