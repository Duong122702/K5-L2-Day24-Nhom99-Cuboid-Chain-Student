# Guideline v1 · Nhom99 · Day 24

**Phạm vi (đổi theo Đơn A, ĐX-06):** 5 lớp cố định Car, Truck, Bus, Pedestrian, Cyclist. Chỉ gán vật có tâm hộp trong **30 m ngang** tính từ LiDAR. Vật có tâm **> 30 m** nằm ngoài phạm vi: **không vẽ mới, xóa hộp đang có**. Mỗi vật một cuboid **Shape**. Kiểm trên Top, Side, Front rồi đối chiếu ảnh camera. Kích thước tham chiếu theo Bảng 4.3 (Day 13). Mỗi dòng audit ghi Rule ID hoặc mã lỗi tương ứng. Trước khi chuyền máy, chạy `checks.py` trên bản vừa lưu (cổng QC).

**Định nghĩa lớp.** Không đổi so với v0. Nhãn CVAT kiểu `cuboid`, tên đúng chữ hoa/thường như cột đầu, nạp bằng `cvat_labels.json` (Raw). `occluded` là thuộc tính có sẵn của CVAT, không thêm thuộc tính khác.

| Lớp | Gồm | Không gồm |
| --- | --- | --- |
| `Car` | Xe chủ yếu chở người: sedan, hatchback, SUV, jeep, minivan, **van chở người**; taxi, xe cảnh sát, cấp cứu thân xe con | Bán tải, van chở hàng (→ Truck) |
| `Truck` | Xe chở hàng hoặc chuyên dụng: **bán tải**, xe tải, xe ben, đầu kéo, **van chở hàng**, xe công trình. Rơ-moóc là Truck, **hộp riêng** tách khỏi đầu kéo | |
| `Bus` | Xe buýt thường, buýt nối toa, xe khách lớn, minibus chở khách | |
| `Pedestrian` | Người đi bộ ở mọi tư thế, **người dắt** xe đạp/xe máy | Người lái hoặc ngồi trên xe hai bánh (→ Cyclist), người trong ô tô, tượng, ma-nơ-canh |
| `Cyclist` | Xe đạp, xe đạp điện, xe máy, xe ba bánh **có người lái**; hộp bao cả xe và người | Xe hai bánh dựng, không có người (không vẽ) |

| Rule ID | Chủ đề | Quy tắc đo được | Sai thì ghi |
| --- | --- | --- | --- |
| [R-99-01] | Thưa điểm, phạm vi | Trong **30 m**: vẽ khi hộp chứa **≥ 5 điểm LiDAR** và thấy được khoảng **15–20% thể tích** vật, hoặc camera thấy rõ vật. Hộp **< 5 điểm** mà camera không xác nhận thì **xóa**. Vật có điểm hoặc thấy rõ trên camera trong 30 m mà không có hộp là thiếu vật. Tâm **> 30 m**: ngoài phạm vi, xóa hộp *(ĐX-06)* | E6 (hộp ma) · E5 (thiếu vật) |
| [R-99-02] | Che khuất | Bật `occluded = 1` khi vật khác (xe, cột, tường) nằm giữa LiDAR và hộp, che **≥ 40% bề ngang góc nhìn** của hộp trên BEV, hoặc **≥ 20% thân vật** trên camera. Mọi cờ `R_OCC` phải được xử lý hoặc ghi lý do trước khi chuyền máy *(ĐX-01)*. Hộp vẫn bao phần bị che suy luận được, **không co hộp theo phần còn điểm** | E8 · E3 nếu co hộp |
| [R-99-03] | Hướng đầu | Mũi tên `+X` chỉ **đầu xe** (đèn pha, kính lái trên camera; đèn hậu là đuôi). Xe đứng yên vẫn chỉ đầu xe. Pedestrian theo hướng đi hoặc hướng mặt, Cyclist theo bánh trước. Hộp ngược chiều với ≥ 2 xe cùng làn thì **bắt buộc mở camera xác nhận**. Lệch **30–90°** là E1 mức chính, **> 90°** là E1 mức nặng | E1 |
| [R-99-04] | Đáy chạm đường | Đáy hộp (z − h/2) cách mặt đường **≤ 0,2 m**, kiểm ở view Side. Hở hoặc chìm **> 0,3 m** là lỗi. Nếu **nóc hộp đã khớp đỉnh cụm điểm** mà đáy hở (h thấp hơn Bảng 4.3) thì **kéo cạnh đáy xuống mặt đường và tăng h** cho tới khi h đạt dung sai của R-99-06 *(ĐX-02)*. Các trường hợp khác thì hạ hoặc nâng **cả hộp**, giữ nguyên h | E2 · E3 |
| [R-99-05] | Ranh giới Car/Truck | **Bán tải** (thùng hở phía sau cabin) là **Truck**. **Van chở người** (có cửa kính dọc hông sau hàng ghế trước) là **Car**. **Van chở hàng** (hông kín) là **Truck**. Không rõ trên camera thì: dài **> 5,3 m** hoặc cao **> 2,1 m** là Truck, còn lại là Car, và ghi `UNCERTAIN_CLASS` | E4 (chính) |
| [R-99-06] | Kích thước và tâm | **Bắt buộc đo** dài, rộng, cao trong CVAT cho mọi hộp trong 30 m. Mỗi mặt hộp sát cụm điểm, **không dư quá 0,15 m** mỗi phía. Lệch **> 5%** (Car, Truck, Bus) hoặc **> 10%** (Pedestrian, Cyclist) so với vật, hoặc ngoài Bảng 4.3 với cùng dung sai, là E3 *(ĐX-05)*. Tâm lệch khỏi cụm điểm **> 0,3 m** thì **dời cả hộp**, không nới cạnh | E3 · E7 |
| [R-99-07] | Pedestrian/Cyclist | Người **đang ngồi** trên xe hai bánh là **Cyclist**, hộp bao cả người và xe. Người **dắt** xe là **Pedestrian**. Xe dựng không người thì **không vẽ**. Nhầm Pedestrian ↔ Cyclist là lỗi nặng | E4 (nặng) |

**Mã lỗi:** nhóm dùng E1–E8 theo mục 8.1 của hướng dẫn lab, **không thêm mã riêng**.

| Mã | Lỗi | Mức |
| --- | --- | --- |
| E1 | Sai hướng | nặng nếu > 90°, chính nếu 30–90° |
| E2 | Đáy hở hoặc chìm > 0,3 m | chính |
| E3 | Kích thước lệch > 5% (Car, Truck, Bus) hoặc > 10% (Pedestrian, Cyclist) | chính |
| E4 | Sai lớp | nặng nếu Pedestrian ↔ Cyclist, còn lại chính |
| E5 | Thiếu vật trong 30 m | nặng |
| E6 | Hộp ma | chính |
| E7 | Lệch tâm > 0,3 m | chính |
| E8 | Sai `occluded` | nhẹ |

**Ca mơ hồ:** không đoán cho xong. Ghi frame, box_id và điều quan sát được vào cột `ghi_chu` kèm loại nghi vấn (`UNCERTAIN_CLASS`, `UNCERTAIN_SCOPE`, `ATTRIBUTE_CHECK`, `LOW_VISIBILITY`), rồi chuyển **TA phân xử**. Quy tắc chỉ đổi qua đề xuất trong `cr_form.csv` đã được duyệt. Hộp lấy mẫu QC còn mơ hồ vì đề xuất chờ duyệt thì đánh dấu `ambiguous_pending=yes`.

## Changelog v0 → v1

| Rule ID | Thay đổi | Mã đề xuất | Duyệt |
| --- | --- | --- | --- |
| Phạm vi, [R-99-01] | 50 m → **30 m**; hộp có tâm > 30 m không vẽ mới, xóa hộp đang có; E5 chỉ tính trong 30 m (luôn mức nặng) | ĐX-06 | Coach, Đơn A |
| [R-99-06], E3 | Dung sai kích thước ±15% → **±5%** (Car, Truck, Bus) và **±10%** (Pedestrian, Cyclist); bắt buộc đo l/w/h | ĐX-05 | Coach, Đơn A |
| [R-99-02] | Tiêu chí bật `occluded` đo được trên BEV (≥ 40% bề ngang góc nhìn bị che) bên cạnh camera (≥ 20% thân vật); xử lý hết cờ `R_OCC` trước khi chuyền | ĐX-01 | Coach |
| [R-99-04] | Cho phép kéo cạnh đáy và tăng h khi nóc đã khớp và h thấp hơn Bảng 4.3 | ĐX-02 | Coach |
| Đầu trang | Chạy `checks.py` làm cổng QC trước khi chuyền máy | — (quy trình vòng 2 của lab) | — |

ĐX-03 ([R-99-03], mở camera trước khi xoay > 30°) và ĐX-04 ([R-99-01], quét frame theo dải khoảng cách) đang `cho_duyet`, **không áp dụng**. Vòng 2 giữ nguyên câu chữ v0 của hai quy tắc này. `checks.py` cập nhật theo Đơn A: `RANGE_M = 30`, `SIZE_TOL` 5%/10%.
