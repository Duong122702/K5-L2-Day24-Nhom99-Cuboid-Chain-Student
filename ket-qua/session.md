# Session · Day 24

## Thông tin phiên

| Mục | Giá trị |
| --- | --- |
| Mã nhóm | Nhom99 |
| Lớp | L2 |
| SEED | 2499 (nhóm tự chọn theo hướng dẫn của coach) |
| SHA256 danh sách frame | `5d6838f7a2125224d2ef84b1264c3eedac61e2589fb1b7726b5be9538fe48cf9` |
| Số frame | 24 (6 frame × 4 phần việc) |
| Phiên bản CVAT / cvat-sdk | 2.83.0 / 2.83.0 |

### Cách chọn frame

Coach cho nhóm tự chọn frame và SEED, mỗi người 6 frame, trừ lead. Nhóm chọn bằng `random.Random(2499)`, không xem nhãn trước khi chọn:

- Sequence 01–04 lấy 5 frame, sequence 05 lấy 4 frame (mỗi sequence 60 frame, chỉ số từ 0). Hai frame cùng sequence cách nhau ít nhất 8 chỉ số.
- Bỏ các frame thưa vật (dưới 8 vật trong 50 m) theo danh sách `SPARSE_FRAMES` của công cụ Day 14.
- Xếp xen kẽ theo sequence rồi chia lần lượt cho L1…L4. Mỗi phần việc có frame của cả 5 sequence (một sequence 2 frame, bốn sequence 1 frame), nên độ khó tương đương.

Lệnh tạo lịch vòng 1:

```sh
python scripts/session.py local/frames.txt TB TC TD TE --out ket-qua/schedule.csv
```

## Thành viên và vai phụ trách

| Bí danh | Tác giả phần việc | Vai phụ trách |
| --- | --- | --- |
| TA | Không (lead) | Điều phối: lịch chuyền, đồng hồ, kiểm tên snapshot, `gold_report.md`, `present.pdf`, nộp |
| TB | L1 | Guideline owner: guideline v0/v1, mã lỗi, đề xuất đổi quy tắc |
| TC | L2 | Script lead: `checks.py`, `script_report.md` |
| TD | L3 | QA lead: `qc5.csv`, `qc5-frames.csv`, `decision.md` |
| TE | L4 | Audit lead: `audit_log_r1/r2.csv`, `member_report_v0/v1.md` |

## Lịch chuyền vòng 1

| Phần việc | Frame | T | K1 | K2 | Task ID CVAT |
| --- | --- | --- | --- | --- | --- |
| L1 | s01f28 s01f44 s02f10 s03f32 s04f41 s05f22 | TB | TC | TD | |
| L2 | s01f58 s02f19 s02f28 s03f04 s04f19 s05f01 | TC | TD | TE | |
| L3 | s01f20 s02f01 s03f18 s03f45 s04f28 s05f09 | TD | TE | TB | |
| L4 | s01f01 s02f54 s03f54 s04f06 s04f53 s05f37 | TE | TB | TC | |

## Vòng 2

Lệnh tạo lịch vòng 2 (giữ tác giả và frame, đổi chỗ K1/K2):

```sh
python scripts/session.py local/frames.txt TB TC TD TE --round 2 --out ket-qua/schedule_r2.csv
```

| Phần việc | T | K1 | K2 |
| --- | --- | --- | --- |
| L1 | TB | TD | TC |
| L2 | TC | TE | TD |
| L3 | TD | TB | TE |
| L4 | TE | TC | TB |

## Nhật ký thay đổi trong phiên

| Giờ | Thay đổi | Căn cứ |
| --- | --- | --- |
| T1 | Đổi từ 5 phần việc (30 frame) sang 4 phần việc (24 frame); lead không giữ phần việc. Chọn lại frame với cùng SEED 2499 | Coach thông báo mỗi người 6 frame, trừ lead |
| Vòng 2 | Lượt T do từng tác giả làm theo lịch. **Lượt K1 và K2 của cả 4 phần do TA làm**, không theo `schedule_r2.csv`; lịch giữ nguyên để đúng quy tắc đổi chỗ K1/K2. `audit_log_r2.csv` ghi `nguoi_kiem = TA`, tên theo lịch ghi ở `ghi_chu` | Các bạn kiểm theo lịch không làm lượt kiểm vòng 2 |
| Vòng 2 | K1 không sửa hộp nào (`r2_L<n>_K1.csv` giống bản T). K2 sửa 17 lỗi sau khi đo lại từng cờ `checks.py` trên đám mây điểm. 34 cờ còn trên bản v1 được TA giữ, lý do ở `co_con_lai_r2.csv` (cạnh kết quả đo LiDAR) | `audit_log_r2.csv`, `co_con_lai_r2.csv` |
| QC 5 | Frame khó do nhóm tự chọn: mỗi phần việc lấy frame còn nhiều cờ `checks.py` nhất trên bản v1 (hòa thì lấy frame có cờ trên nhiều hộp hơn, rồi nhiều hộp hơn): L1 s02f10 (3 cờ), L2 s03f04 (4 cờ / 4 hộp), L3 s05f09 (4 cờ), L4 s03f54 (3 cờ). Mẫu 60 hộp, seed 2499, 16 hộp ở frame khó. Quét E5: 8 frame, mỗi phần frame thưa hộp nhất và một frame bốc ngẫu nhiên | Coach cho nhóm tự chọn frame khó |
