# Báo cáo điểm yếu v0 · Nhóm Nhom99

Nguồn: `audit_log_r1.csv` (28 dòng: 13 dòng ở lượt 2, 15 dòng ở lượt 3) và `audit_report_r1.json`. Lịch theo `schedule.csv`. TA điều phối, không giữ phần việc nên không có trong các bảng.

Cách đếm:

- **Lỗi của tác giả** là lỗi tìm thấy trên phần việc của tác giả, gồm lỗi tác giả gây ra (`nguon_loi=T`) và lỗi pre-label tác giả để lọt (`nguon_loi=PL`).
- **Bỏ lọt** là lỗi `T`/`PL` mà K1 đã nhận kiểm nhưng K2 mới tìm ra.
- **Gây thêm** là lỗi `nguon_loi=K1`: K1 đổi đúng thuộc tính đó và K2 phải sửa lại.

## Bảng 1 · Mã lỗi × tác giả

| Tác giả (phần) | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng | Trong đó nguồn T |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| TB (L1) | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 | 2 |
| TC (L2) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TD (L3) | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 |
| TE (L4) | 0 | 5 | 5 | 0 | 0 | 0 | 0 | 10 | 20 | 0 |
| **Cộng** | 2 | 5 | 5 | 0 | 2 | 0 | 0 | 10 | 24 | 2 |

4 dòng còn lại của nhật ký là lỗi do K1 gây thêm, xem Bảng 2.

## Bảng 2 · Lỗi bị bỏ lọt × người kiểm (K1 bỏ, K2 mới bắt)

| Người kiểm (K1 của) | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng bỏ lọt | Gây thêm |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| TB (L4) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 10 | 0 |
| TC (L1) | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 |
| TD (L2) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 (E1) |
| TE (L3) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 (E1, E2, E7) |

Số lỗi mỗi người tìm được:

| Người kiểm | Lỗi tìm được khi là K1 | Lỗi tìm được khi là K2 |
| --- | ---: | ---: |
| TB | 10 (L4) | 3 (L3) |
| TC | 1 (L1) | 10 (L4) |
| TD | 0 (L2) | 1 (L1) |
| TE | 2 (L3) | 1 (L2) |

## Mỗi người một điểm yếu, một hành động

| Thành viên | Điểm yếu (có số) | Hành động đo được ở vòng 2 | Chỉ số kiểm tra |
| --- | --- | --- | --- |
| TB | Khi là K1 của L4, bỏ lọt **10/10 lỗi E8** (occluded chưa bật ở s03f54, s04f06, s04f53, s05f37). K2 mới bắt | Ở lượt K1, với mọi hộp có xe hoặc vật chắn phía trước, mở camera kiểm che khuất và xử lý hết cờ `R_OCC` trước khi chuyền | E8 bỏ lọt ở phần TB làm K1 vòng 2 (L3) ≤ 2, tức giảm ≥ 80% |
| TC | Tác giả L2: **45/78 hộp Car** trong `r1_L2_K2.csv` có cùng kích thước 4,1553 × 1,7811 × 1,641 m (chép hộp, không chỉnh theo cụm điểm). 4 hộp Car quá khổ bị `R_LOP` gắn cờ | Sau khi chép hộp, chỉnh l/w/h theo cụm điểm từng xe (mỗi mặt sát cụm ≤ 0,15 m theo R-99-06) | Tỉ lệ Car trùng kích thước trong `r2_L2_K2.csv` ≤ 10%; cờ `R_LOP`/`R_SIZE` trên L2 bằng 0 hoặc có lý do ghi trong nhật ký |
| TD | **3/4 dòng E1** liên quan TD: tác giả L3 để lọt 2 hộp lệch hướng 33–34° (s05f09), và khi là K1 L2 xoay hộp #258 lệch 54° rồi bị K2 trả lại | Không xoay hộp khi chưa mở camera đối chiếu đầu xe. Ở lượt tác giả, kiểm hướng mọi hộp lệch trục làn > 30° | Số dòng E1 liên quan TD ở vòng 2 (để lọt và gây thêm) ≤ 1 |
| TE | Tác giả L4 để lọt **20/28 dòng audit** từ pre-label: E2 ×5 và E3 ×5 (đáy hở, h thấp), E8 ×10 | Ở lượt tác giả, kiểm đáy ở view Side và occluded cho từng hộp; chạy `checks.py` và xử lý cờ `R_DAY`, `R_OCC` trước khi chuyền | Lỗi pre-label còn sót trên L4 mà K1/K2 tìm thấy ở vòng 2 ≤ 5, tức giảm ≥ 75% |

## Lỗi lặp lại cả nhóm → đề xuất đổi quy tắc đã gửi

| Mã lỗi | Số lần | Quy tắc gây ra | Mã đề xuất đổi quy tắc |
| --- | ---: | --- | --- |
| E8 | 10 | [R-99-02] Che khuất: "≥ 20% thân vật" khó đo trên BEV | ĐX-01 |
| E2 + E3 (cùng hộp) | 5 + 5 | [R-99-04] Đáy: v0 bắt giữ nguyên h, trong khi pre-label có h thấp | ĐX-02 |
| E1 | 4 | [R-99-03] Hướng đầu: chưa bắt người kiểm mở camera trước khi xoay | ĐX-03 |
| E5 | 2 | [R-99-01] Thưa điểm: chưa có bước quét frame theo dải khoảng cách | ĐX-04 |

## Lưu ý

Báo cáo này là phản hồi nghề nghiệp, không dùng để xếp hạng. Số liệu chỉ đếm lỗi người kiểm đã sửa trong snapshot. Lỗi cả ba lượt cùng bỏ sót sẽ chỉ lộ ra khi so Gold.
