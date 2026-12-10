# Guideline v0 · Nhom99 · Day 24

**Phạm vi:** 5 lớp cố định Car, Truck, Bus, Pedestrian, Cyclist. Gán mọi vật có tâm hộp trong **50 m ngang** tính từ LiDAR. Mỗi vật một cuboid **Shape**. Kiểm trên Top, Side, Front rồi đối chiếu ảnh camera. Kích thước tham chiếu theo Bảng 4.3 (Day 13). Mỗi dòng audit ghi Rule ID hoặc mã lỗi tương ứng.

**Định nghĩa lớp.** Nhãn CVAT kiểu `cuboid`, tên đúng chữ hoa/thường như cột đầu, nạp bằng `cvat_labels.json` (Raw). `occluded` là thuộc tính có sẵn của CVAT, không thêm thuộc tính khác.

| Lớp | Gồm | Không gồm |
| --- | --- | --- |
| `Car` | Xe chủ yếu chở người: sedan, hatchback, SUV, jeep, minivan, **van chở người**; taxi, xe cảnh sát, cấp cứu thân xe con | Bán tải, van chở hàng (→ Truck) |
| `Truck` | Xe chở hàng hoặc chuyên dụng: **bán tải**, xe tải, xe ben, đầu kéo, **van chở hàng**, xe công trình. Rơ-moóc là Truck, **hộp riêng** tách khỏi đầu kéo | |
| `Bus` | Xe buýt thường, buýt nối toa, xe khách lớn, minibus chở khách | |
| `Pedestrian` | Người đi bộ ở mọi tư thế, **người dắt** xe đạp/xe máy | Người lái hoặc ngồi trên xe hai bánh (→ Cyclist), người trong ô tô, tượng, ma-nơ-canh |
| `Cyclist` | Xe đạp, xe đạp điện, xe máy, xe ba bánh **có người lái**; hộp bao cả xe và người | Xe hai bánh dựng, không có người (không vẽ) |

| Rule ID | Chủ đề | Quy tắc đo được | Sai thì ghi |
| --- | --- | --- | --- |
| [R-99-01] | Thưa điểm | Vẽ khi hộp chứa **≥ 5 điểm LiDAR** và thấy được khoảng **15–20% thể tích** vật, hoặc camera thấy rõ vật. Hộp **< 5 điểm** mà camera không xác nhận thì **xóa**. Vật có điểm hoặc thấy rõ trên camera trong 50 m mà không có hộp là thiếu vật | E6 (hộp ma) · E5 (thiếu vật) |
| [R-99-02] | Che khuất | Bật `occluded` khi **≥ 20% thân vật** bị vật khác che (nhìn trên camera, hoặc mặt hướng về LiDAR mất điểm). Hộp vẫn bao phần bị che suy luận được, kích thước giữ theo Bảng 4.3, **không co hộp theo phần còn điểm** | E8 · E3 nếu co hộp |
| [R-99-03] | Hướng đầu | Mũi tên `+X` chỉ **đầu xe** (đèn pha, kính lái trên camera; đèn hậu là đuôi). Xe đứng yên vẫn chỉ đầu xe. Pedestrian theo hướng đi hoặc hướng mặt, Cyclist theo bánh trước. Hộp ngược chiều với ≥ 2 xe cùng làn thì **bắt buộc mở camera xác nhận**. Lệch **30–90°** là E1 mức chính, **> 90°** là E1 mức nặng | E1 |
| [R-99-04] | Đáy chạm đường | Đáy hộp (z − h/2) cách mặt đường **≤ 0,2 m**, kiểm ở view Side. Hạ hoặc nâng **cả hộp**, không kéo cạnh đáy (giữ nguyên h). Hở hoặc chìm **> 0,3 m** là lỗi | E2 |
| [R-99-05] | Ranh giới Car/Truck | **Bán tải** (thùng hở phía sau cabin) là **Truck**. **Van chở người** (có cửa kính dọc hông sau hàng ghế trước) là **Car**. **Van chở hàng** (hông kín) là **Truck**. Không rõ trên camera thì: dài **> 5,3 m** hoặc cao **> 2,1 m** là Truck, còn lại là Car, và ghi `UNCERTAIN_CLASS` | E4 (chính) |
| [R-99-06] | Kích thước và tâm | Mỗi mặt hộp sát cụm điểm, **không dư quá 0,15 m** mỗi phía. Dài, rộng, cao lệch **> 15%** so với vật hoặc ngoài Bảng 4.3 ±15% là E3. Tâm lệch khỏi cụm điểm **> 0,3 m** thì **dời cả hộp**, không nới cạnh | E3 · E7 |
| [R-99-07] | Pedestrian/Cyclist | Người **đang ngồi** trên xe hai bánh là **Cyclist**, hộp bao cả người và xe. Người **dắt** xe là **Pedestrian**. Xe dựng không người thì **không vẽ**. Nhầm Pedestrian ↔ Cyclist là lỗi nặng | E4 (nặng) |

**Mã lỗi:** nhóm dùng E1–E8 theo mục 8.1 của hướng dẫn lab, **không thêm mã riêng**.

| Mã | Lỗi | Mức |
| --- | --- | --- |
| E1 | Sai hướng | nặng nếu > 90°, chính nếu 30–90° |
| E2 | Đáy hở hoặc chìm > 0,3 m | chính |
| E3 | Kích thước lệch > 15% | chính |
| E4 | Sai lớp | nặng nếu Pedestrian ↔ Cyclist, còn lại chính |
| E5 | Thiếu vật | nặng nếu ≤ 30 m, chính nếu 30–50 m |
| E6 | Hộp ma | chính |
| E7 | Lệch tâm > 0,3 m | chính |
| E8 | Sai `occluded` | nhẹ |

**Ca mơ hồ:** không đoán cho xong. Ghi frame, box_id và điều quan sát được vào cột `ghi_chu` kèm loại nghi vấn (`UNCERTAIN_CLASS`, `UNCERTAIN_SCOPE`, `ATTRIBUTE_CHECK`, `LOW_VISIBILITY`), rồi chuyển **TA phân xử**. Quy tắc chỉ đổi qua đề xuất trong `cr_form.csv` đã được duyệt.
