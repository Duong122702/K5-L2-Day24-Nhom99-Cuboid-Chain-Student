# Quyết định QC 5 · Nhom99 · Day 24

## Quyết định: **Rework**

Hai căn cứ, mỗi căn cứ đủ để ra Rework theo mục 8.5:

1. **Một E5 nặng đã xác minh trong lượt quét frame.** Frame s04f28 (L3) có một vật cách xe 11,6 m không có hộp. Đó là cụm 347 điểm tại (−3,5; 11,0), dài 1,9 m, cao 1,4 m, đúng chỗ hộp Pedestrian #32156 bị xóa ở lượt K2 vòng 2. TA xác nhận đây là vật thật.
2. **Lỗi chính trong mẫu cuboid là 6/60 = 10%**, vượt ngưỡng 5%. Khoảng tin cậy Wilson 95% là 4,7–20,1%, nên kể cả cận dưới cũng gần sát ngưỡng.

Đã quét đủ 8/8 frame trong danh sách. Việc phân xử 2 hộp mơ hồ không đổi được quyết định này.

## Lô đã khóa

| Mục | Giá trị |
| --- | --- |
| Lô | Nhom99 · 4 phần việc L1–L4 · 24 frame (`schedule_r2.csv`) |
| Task CVAT | L1 = 40, L2 = 41, L3 = 42, L4 = 43 (D24-NHOM99-L&lt;n&gt;-R2) |
| Bộ snapshot v1 | `r2_L1_K2.csv` sha256 `1ab270dead05230c…`, `r2_L2_K2.csv` `6b2cc2938ac60b49…`, `r2_L3_K2.csv` `d6aa244d2504f97a…`, `r2_L4_K2.csv` `949e18f3008d907a…` (214 hộp, mọi hộp có tâm ≤ 30 m) |
| Mốc commit | `4be293b`; bộ v1 chưa được commit khi kiểm, nên khóa bằng mã băm ở trên |
| Guideline | v1 (Đơn A: ĐX-01, ĐX-02, ĐX-05, ĐX-06; ĐX-03 và ĐX-04 còn `cho_duyet`) |
| Người ký | TA (QA và phân xử) |

## Mẫu cuboid (`qc5.csv`)

**Cách rút mẫu** (`local/qc5_mau.py`, seed 2499):

- Mỗi phần việc 15 hộp, đủ mọi lớp có trong phần đó, phần còn lại chia đều theo dải 0–10, 10–20 và 20–30 m.
- Mỗi frame khó có tối thiểu 2 hộp.
- Không có dải 30–50 m, vì bộ v1 đã xóa mọi hộp có tâm > 30 m theo ĐX-06.

**Frame khó** do nhóm tự chọn theo hướng dẫn của Coach. Mỗi phần việc lấy frame còn nhiều cờ `checks.py` nhất trên bộ v1: L1 s02f10, L2 s03f04, L3 s05f09, L4 s03f54.

**Cách chấm:**

- **52 hộp đạt theo số đo** trên đám mây điểm: đáy lệch mặt đường sát hộp ≤ 0,3 m, kích thước trong dải Bảng 4.3 ± dung sai v1, và cờ `checks.py` nếu có đã bị số đo bác bỏ. 52 hộp này **không được mở camera từng hộp**.
- **8 hộp có dấu hiệu lỗi:** TA xem và quyết định từng hộp.

| Mục phiếu | Số |
| --- | ---: |
| Cuboid duy nhất đã kiểm | 60 |
| Lỗi nặng | 0 |
| Lỗi chính | 6 (E2 × 5, E3 × 1) |
| Lỗi nhẹ | 0 |
| Cuboid chờ phân xử | 2 |
| Số cuboid ở phần việc ít mẫu nhất | 15 |
| Cuboid trong frame khó | 16 |
| Truck/Bus đã lấy mẫu | 6 (Truck 3, Bus 3) |

**Lỗi chính đã xác minh:**

| qc_id | Phần | Frame | Hộp | Lỗi | Số đo |
| --- | --- | --- | --- | --- | --- |
| Q03 | L1 | s01f28 | Truck #31941 | E2 | đáy hở 0,35 m |
| Q19 | L2 | s01f58 | Car #32016 | E2 | đáy chìm 0,50 m |
| Q27 | L2 | s03f04 | Car #32055 | E2 | đáy hở 0,34 m |
| Q32 | L3 | s01f20 | Car #32099 | E2 | đáy hở 0,30 m |
| Q42 | L3 | s05f09 | Car #32162 | E2 | đáy hở 0,32 m |
| Q45 | L3 | s05f09 | Truck #32176 | E3 | w 3,17 m, cụm điểm rộng 2,51 m |

**Chờ phân xử:**

- Q26, Car #32053: cao 2,20 m, nghi Truck/van (`UNCERTAIN_CLASS`).
- Q34, Car #32109: nghi ngược hướng các xe cùng làn. Hộp này đánh dấu `ambiguous_pending=yes` vì quy tắc liên quan là R-99-03, mà đề xuất ĐX-03 đang `cho_duyet`.

## Quét frame (`qc5-frames.csv`)

**Danh sách quét:** 8 frame, mỗi phần việc gồm frame thưa hộp nhất và một frame bốc ngẫu nhiên (seed 2499):

- L1: s03f32, s02f10
- L2: s02f28, s01f58
- L3: s02f01, s04f28
- L4: s05f37, s03f54

| Mục phiếu | Số |
| --- | ---: |
| Frame trong danh sách quét | 8 |
| Frame đã quét | 8 |
| Frame có E5 đã xác minh | 1 |
| E5 nặng (≤ 30 m) | 1 |
| E5 chính (> 30–50 m) | 0 (ngoài phạm vi v1) |
| Phát hiện chờ phân xử | 0 |

**Cách quét:** TA quét từng frame trong 30 m trên CVAT. Ở mỗi frame, `local/qc5_trang.py` đánh dấu sẵn các cụm điểm chưa có hộp (cao hơn mặt đường 0,3–2,8 m, ≥ 25 điểm), và TA xem từng cụm đó. Ở 7 frame, các cụm còn lại chủ yếu là tường và cây; không thấy vật nào thiếu hộp. Frame duy nhất có E5 là s04f28.

## Việc Rework

1. **Khôi phục vật ở s04f28.** Vẽ lại hộp tại (−3,5; 11,0), lớp xác định trên camera (Cyclist hoặc Pedestrian). Rà các hộp khác bị xóa ở K2 để chắc không còn trường hợp tương tự.
2. **Sửa đáy (E2).** Gồm 5 hộp trong mẫu, cộng 17 hộp còn cờ `R_DAY` mà số đo LiDAR đề xuất sửa (`co_con_lai_r2.csv`, cột `do_lai_lidar`). Mẫu cho thấy loại cờ này phần lớn là lỗi thật, không phải cờ giả.
3. **Thu w của Truck #32176** theo cụm điểm, về khoảng 2,7 m.
4. **Phân xử Q26 và Q34** trên camera. Q34 chờ kết quả duyệt ĐX-03.
5. Xuất lại bộ v1, chạy `checks.py`, rút mẫu QC 5 mới với seed khác, rồi quét đủ danh sách frame.

## Giới hạn của lần kiểm này

- **52 hộp đạt chỉ dựa trên số đo LiDAR**, không xem camera từng hộp. Lỗi lớp (E4), hướng (E1) và occluded (E8) không đo được bằng hình học nên có thể còn sót trong nhóm này. Vì vậy 6/60 là cận dưới của tỷ lệ lỗi chính.
- **Một người kiểm.** TA vừa làm lượt kiểm K1/K2 của vòng 2 vừa làm QA, nên QC 5 không độc lập với người kiểm cuối.
