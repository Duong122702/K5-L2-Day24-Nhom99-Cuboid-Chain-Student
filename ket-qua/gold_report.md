# Đối chiếu Gold · Nhom99 · Day 24

## Trạng thái: Coach không cung cấp Gold

Trong buổi, Coach không mở Gold và không chiếu bảng kết quả cho nhóm. Vì vậy tệp này **không có số F1, số ca ngược đầu, sai đáy hay sai kích thước nào từ Gold**. Nhóm không tự tính các số đó từ nguồn khác.

Bộ nhãn để Coach so Gold là bộ v1 đã khóa trước QC 5 (xem `decision.md`):

| Phần việc | Tệp | sha256 (16 ký tự đầu) |
| --- | --- | --- |
| L1 | `snapshots/r2_L1_K2.csv` | `1ab270dead05230c` |
| L2 | `snapshots/r2_L2_K2.csv` | `6b2cc2938ac60b49` |
| L3 | `snapshots/r2_L3_K2.csv` | `d6aa244d2504f97a` |
| L4 | `snapshots/r2_L4_K2.csv` | `949e18f3008d907a` |

## Bảng chiếu của Coach

| Chỉ số | Giá trị |
| --- | --- |
| F1 theo lớp (Car, Pedestrian, Cyclist, Truck, Bus) | Coach không chiếu |
| F1 có trọng số theo số hộp Gold | Coach không chiếu |
| Số ca ngược đầu (> 90°) | Coach không chiếu |
| Sai đáy trung bình (m) | Coach không chiếu |
| Sai kích thước trung bình (%) | Coach không chiếu |
| Bắt thật / gây thêm / bỏ lọt (T → K1, K1 → K2) | Coach không chiếu |

## Ba nhận xét có số, chưa có Gold xác nhận

Các số dưới đây lấy từ phiếu QC 5 (`qc5.csv`, `qc5-frames.csv`), số đo LiDAR (`co_con_lai_r2.csv`) và snapshot. Chúng là ước lượng của nhóm, **không thay cho số Gold**.

### 1. Lỗi còn sót sau v1: chủ yếu là đáy hộp (E2)

- Mẫu QC 5 có **6/60 hộp lỗi chính (10%)**: E2 × 5, E3 × 1. Khoảng tin cậy Wilson 95% là 4,7–20,1%.
- **4/5 lỗi E2** nằm trên hộp còn cờ `R_DAY` mà lượt K2 vòng 2 đã giữ như cờ giả: #31941, #32055, #32099, #32162.
- Mẫu có 7 hộp mang cờ mà số đo LiDAR đề xuất sửa. QC 5 xác nhận **5/7** là lỗi thật (E2 × 4, E3 × 1). Ngược lại, 2/2 hộp mang cờ mà số đo cho là đạt đều qua QC 5.
- Bản v1 còn 34 cờ trên 30 hộp. Ở 21 hộp, số đo đề xuất sửa (24 cờ, xem `co_con_lai_r2.csv`). Nếu tỉ lệ 5/7 đúng cho cả 21 hộp, khoảng 15 hộp v1 còn sai đáy hoặc kích thước.

### 2. Một thao tác kiểm đã gây thêm lỗi: xóa hộp khi chưa mở camera

- Ở vòng 1, `checks.py` gắn cờ `R_LOP` cho Pedestrian #10484 (L3 s04f28, 1,93 × 1,08 × 1,84 m, 386 điểm), nghi là **Cyclist**. Lỗi này là E4, mức nặng theo R-99-07. Cả 3 lượt vòng 1 giữ nguyên hộp.
- Ở lượt K2 vòng 2, cùng hộp này (#32156) **bị xóa** và ghi là E6 (hộp ma).
- Lượt quét QC 5 tìm thấy cụm **347 điểm** tại (−3,5; 11,0), cách xe 11,6 m, không có hộp. Đây là **E5 nặng**, nặng hơn lỗi ban đầu.
- Vòng 1 cũng có **4 lỗi do K1 gây thêm**:
  - xoay hộp sai hướng: #258 và #10405 (E1);
  - dời tâm 0,50 m: #10393 (E7);
  - nâng đáy 0,35 m: #10410 (E2).

**Cách phòng:**

- Với cờ `R_LOP` thì đổi lớp, không xóa.
- Chỉ xóa hoặc xoay hộp sau khi mở camera.
- Trước khi xóa, kiểm số điểm trong hộp. Hộp có hàng trăm điểm không thể là hộp ma.

### 3. Pre-label sai mà cả nhóm không sửa

- Car #10396 (L3 s01f20) và Car #10458 (L3 s05f09) giữ nguyên z, l, w, h của pre-label qua **7 snapshot**: r0, rồi T/K1/K2 của hai vòng. Ở vòng 2 hai hộp này mang mã #32099 và #32162.
- Ở vòng 1, K1 có xoay #10458 khoảng 23° nhưng không ai chỉnh đáy.
- QC 5 đo đáy hở **0,30 m** (#32099) và **0,32 m** (#32162) so với mặt đường sát hộp.
- Cả hai hộp đều bị `R_DAY` gắn cờ ở vòng 2, nhưng vẫn được giữ.
- Đây là lỗi kiểu "pre-label có vẻ đúng nên không ai mở view Side". Theo `member_report_v0.md`, đây cũng là nhóm lỗi lặp nhiều nhất ở L4 vòng 1 (E2 × 5).

## Việc cần làm khi Coach chiếu Gold

Điền bảng chiếu ở trên. Sau đó kiểm 3 dự đoán:

1. Các hộp `R_DAY` đã giữ có sai đáy > 0,2 m so với Gold không.
2. Ở s04f28 có vật Gold nào không có cặp ghép không.
3. #32109 có ngược đầu không. Hộp này nghi ngược hướng các xe cùng làn và đang chờ ĐX-03.
