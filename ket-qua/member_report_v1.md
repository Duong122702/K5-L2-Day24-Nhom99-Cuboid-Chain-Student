# Báo cáo điểm yếu v1 · Nhóm Nhom99

Nguồn: `audit_log_r2.csv` (17 dòng, đều ở lượt 3), `audit_report_r2.json`, các snapshot `r2_L<n>_{T,K1,K2}.csv`, `co_con_lai_r2.csv` và số liệu vòng 1 trong `member_report_v0.md`.

## Vòng 2 diễn ra thế nào

- **Lượt T** do từng tác giả làm trên phần của mình như lịch: TB (L1), TC (L2), TD (L3), TE (L4).
- **Lượt K1 và K2 của cả 4 phần do TA làm**, không theo lịch `schedule_r2.csv` (lịch vẫn giữ để đúng quy tắc đổi chỗ K1/K2). Nhật ký ghi `nguoi_kiem = TA`, cột `ghi_chu` ghi tên người theo lịch.
- **K1 không sửa hộp nào**: 4 snapshot `r2_L<n>_K1.csv` giống hệt bản T. Toàn bộ 17 lỗi do K2 (TA) sửa, sau khi đo lại từng cờ `checks.py` trên đám mây điểm.
- 34 cờ còn trên bản v1 được TA giữ, lý do ở `co_con_lai_r2.csv`. Với 5 cờ, số đo LiDAR cũng cho thấy hộp đạt. Với 29 cờ, TA quyết định giữ sau khi xem trên CVAT, trong khi số đo LiDAR vẫn đề xuất sửa (chủ yếu R_DAY, đáy hở 0,26–0,60 m). Cả hai được ghi cạnh nhau trong tệp đó.

Hệ quả: **chỉ đo được các mục tiêu gắn với lượt tác giả.** Mục tiêu gắn với vai K1 (TB, một phần của TD) không đo được ở vòng 2. Phần "lỗi còn tồn sau K1" trong `audit_report_r2.json` gán theo lịch cho TB…TE, nhưng thực tế là lỗi TA bỏ qua ở lượt K1, nên không dùng để đánh giá từng người.

## Lỗi vòng 2 theo tác giả

| Tác giả (phần) | Số hộp T | E3 | E6 | E7 | Tổng | Nguồn T | Nguồn PL | Cờ `checks.py` trên bản T → v1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| TB (L1) | 51 | 3 | 0 | 0 | 3 | 0 | 3 | 8 → 6 |
| TC (L2) | 66 | 5 | 0 | 0 | 5 | 3 | 2 | 12 → 9 |
| TD (L3) | 56 | 6 | 1 | 1 | 8 | 2 | 6 | 19 → 12 |
| TE (L4) | 42 | 1 | 0 | 0 | 1 | 1 | 0 | 9 → 7 |
| **Cộng** | 215 | 15 | 1 | 1 | 17 | 6 | 11 | 48 → 34 |

Không có lỗi E1, E2, E4, E5, E8 nào được sửa ở vòng 2. Các cờ R_DAY (E2), R_LOP (E4), R_HUONG (E1), R_OCC (E8) còn lại đều được giữ, xem `co_con_lai_r2.csv`.

## Mục tiêu và tỷ lệ đạt

Tỷ lệ đạt = (V2 − V1) / (Mục tiêu − V1), giới hạn trong khoảng 0 đến 1.

| Thành viên | Chỉ số | V1 | Mục tiêu | V2 | Tỷ lệ đạt |
| --- | --- | ---: | ---: | ---: | ---: |
| TB | E8 bỏ lọt khi làm K1 (vòng 2: L3) | 10 | ≤ 2 | không đo được | — |
| TC | Tỉ lệ hộp Car trùng kích thước 4,155 × 1,781 × 1,641 m trên L2 | 45/78 (58%) | ≤ 10% | 32/59 (54%) | 0,07 |
| TD | Dòng E1 liên quan TD (để lọt khi là tác giả + gây thêm khi là K1) | 3 | ≤ 1 | 0 (chỉ phần tác giả) | 1,00* |
| TE | Lỗi pre-label còn sót trên L4 mà K1/K2 tìm thấy | 20 | ≤ 5 | 0 | 1,00 (tính ra 1,33) |

\* Chỉ đo nửa tác giả của chỉ số. Nửa "gây thêm khi là K1" không đo được vì TD không làm K1 ở vòng 2.

## Giải thích khác biệt

- **TB:** mục tiêu đặt cho vai K1 của L3, nhưng K1 L3 do TA làm. Không có số V2. Ở lượt tác giả L1, TB để lọt 3 lỗi E3 đều từ pre-label (`nguon_loi = PL`).
- **TC:** gần như không đạt. Lượt T giữ 32/59 hộp Car cùng một kích thước chép sẵn. Việc giảm từ 78 xuống 59 hộp Car chủ yếu do xóa hộp ngoài 30 m (ĐX-06), không phải do chỉnh kích thước. 3 lỗi E3 nguồn T trên L2 (#32052, #32054, #32056) đều thuộc nhóm hộp này. Hai cờ R_LOP trên L2 (#32053, #32056) được giữ có lý do trong `co_con_lai_r2.csv`, đạt vế thứ hai của mục tiêu.
- **TD:** không có dòng E1 nào ở vòng 2. Cờ R_HUONG trên #32109 (L3) được giữ sau khi xem trên CVAT, không có số đo xác nhận hướng, nên kết quả này cần đối chiếu Gold.
- **TE:** không còn lỗi pre-label nào bị tìm thấy trên L4. Lỗi duy nhất là E3 nguồn T: #32258 bị cắt l từ 8,01 xuống 5,56 m ở K2, trong khi cụm điểm dài khoảng 6,8 m.

**Lưu ý so sánh hai vòng:**

- **Khác điểm xuất phát.** Vòng 1 xuất phát từ pre-label của máy, vòng 2 từ bản K2 vòng 1 đã được sửa một lượt. V2 thấp hơn V1 một phần do điểm xuất phát sạch hơn, không chỉ do hành động cải thiện.
- **Khác người kiểm và phạm vi.** Vòng 2 chỉ có một người kiểm (TA) và phạm vi đổi từ 50 m xuống 30 m.
- **"0 lỗi tìm thấy" không có nghĩa là không có lỗi.** Nó cũng có thể là lỗi người kiểm không bắt. 29 cờ giữ ngược với số đo là chỗ cần xem khi mở Gold.

## Lưu ý

Báo cáo này là phản hồi nghề nghiệp, không dùng để xếp hạng.
