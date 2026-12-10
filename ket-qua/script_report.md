# Báo cáo script · Nhom99 · vòng 1

## Phạm vi đo

- Script: `ket-qua/checks.py` có **8 luật**: 3 luật mẫu (`R_DAY`, `R_SIZE`, `R_PTS`) và 5 luật mới (`R_OCC`, `R_HUONG`, `R_LOP`, `R_TAM`, `R_TRUNG`).
- Đo bằng `scripts/script_eval.py --round 1` trên 8 snapshot trước lượt kiểm: `r1_L1..L4_T.csv` (đối chiếu dòng audit lượt 2) và `r1_L1..L4_K1.csv` (đối chiếu dòng audit lượt 3). Không đo trên `_K2`.
- Nhật ký: `audit_log_r1.csv`, 28 dòng. Mỗi dòng ứng với một thay đổi vượt ngưỡng guideline v0 giữa hai snapshot liên tiếp (cột `ghi_chu` ghi `nguồn: so T->K1` hoặc `so K1->K2`). Vì vậy recall ở đây đo trên **các lỗi người kiểm đã sửa**. Lỗi không ai sửa không có trong mẫu số.
- 26 dòng audit đối chiếu được. 2 dòng E5 (thiếu vật) không có hộp trong snapshot được kiểm nên nằm ngoài mẫu (`audit_ngoai_mau`).
- Tệp đầu ra: `script_eval_r1.json`, `flags_eval_r1.csv`.

## Tổng

| Chỉ số | Tử số | Mẫu số | Giá trị |
| --- | ---: | ---: | ---: |
| Recall (cờ khớp / lỗi audit đối chiếu được) | 13 | 26 | **0,50** |
| Precision tối thiểu (cờ khớp / tổng cờ) | 13 | 215 | **0,06** |

Mỗi hộp không đổi giữa T và K1 được chạy hai lần (một lần trên mỗi snapshot), nên 215 cờ tương ứng khoảng 110 hộp. Precision chỉ là cận dưới: cờ không khớp audit có thể là lỗi cả ba lượt cùng bỏ sót (xem mục "Cờ không khớp nhưng có thể là lỗi thật").

## Theo mã lỗi

| Mã | Audit đối chiếu được | Cờ | Khớp | Recall | Precision tối thiểu |
| --- | ---: | ---: | ---: | --- | --- |
| E1 | 4 | 4 | 0 | 0/4 = 0,00 | 0/4 = 0,00 |
| E2 | 6 | 75 | 6 | 6/6 = **1,00** | 6/75 = 0,08 |
| E3 | 5 | 18 | 0 | 0/5 = 0,00 | 0/18 = 0,00 |
| E4 | 0 | 12 | 0 | `null` (0 dòng audit) | 0/12 = 0,00 |
| E5 | 0 (2 ngoài mẫu) | 0 | 0 | `null` (không có hộp để gắn cờ) | `null` (0 cờ) |
| E6 | 0 | 4 | 0 | `null` (0 dòng audit) | 0/4 = 0,00 |
| E7 | 1 | 12 | 1 | 1/1 = **1,00** | 1/12 = 0,08 |
| E8 | 10 | 90 | 6 | 6/10 = **0,60** | 6/90 = 0,07 |

`null` giữ nguyên như `script_eval.py` trả về. Recall E4/E6 là `null` vì vòng 1 không ai ghi lỗi E4 hay E6. Precision E5 là `null` vì không luật nào gắn cờ E5: lỗi thiếu vật không có hộp để gắn.

## Theo luật

| Luật | Mã | Căn cứ | Cờ | Khớp | Precision tối thiểu |
| --- | --- | --- | ---: | ---: | --- |
| `R_DAY` (mẫu) | E2 | R-99-04 | 75 | 6 | 6/75 = 0,08 |
| `R_SIZE` (mẫu) | E3 | Bảng 4.3 ±15% | 18 | 0 | 0/18 = 0,00 |
| `R_PTS` (mẫu) | E6 | R-99-01 | 4 | 0 | 0/4 = 0,00 |
| `R_OCC` (mới) | E8 | R-99-02 | 90 | 6 | 6/90 = 0,07 |
| `R_HUONG` (mới) | E1 | R-99-03 | 4 | 0 | 0/4 = 0,00 |
| `R_LOP` (mới) | E4 | R-99-05, R-99-07 | 12 | 0 | 0/12 = 0,00 |
| `R_TAM` (mới) | E7 | R-99-06 | 12 | 1 | 1/12 = 0,08 |
| `R_TRUNG` (mới) | E6 | R-99-01 | 0 | 0 | `null` (0 cờ: vòng 1 không có hộp trùng) |

## Ví dụ cờ đúng (khớp audit)

1. **`R_OCC` · `r1_L4_K1.csv` s05f37 #3776 · E8.** Có vật gần hơn cắt tia nhìn trên ≥ 40% bề ngang góc nhìn của hộp mà `occluded=0`. K2 bật occluded ở lượt 3. Cùng frame, luật còn bắt đúng #3777, #3779, #3781.
2. **`R_DAY` · `r1_L4_T.csv` s04f53 #3762 · E2.** Đáy hộp pre-label hở so với mặt đất. K1 hạ đáy 0,60 m (h 1,32 → 1,92 m). Luật bắt cả 5 hộp L4 mà K1 sửa đáy (#3652, #3669, #3742, #3747, #3762), recall E2 = 6/6.
3. **`R_TAM` · `r1_L3_K1.csv` s01f20 #10393 · E7.** K1 dời tâm hộp đúng 0,50 m theo x, cụm điểm tràn khỏi một phía hộp. K2 trả hộp về vị trí pre-label. Đây là lỗi **do K1 gây thêm** (`nguon_loi=K1`). Tương tự, `R_DAY` bắt #10410 khi K1 nâng hộp 0,35 m. Như vậy chạy script trước khi chuyền máy sẽ chặn được lỗi do chính người kiểm tạo ra.

## Ví dụ cờ nhầm (đã mở bằng `bev_viz.py`)

1. **`R_HUONG` · `r1_L4_T.csv` s03f54 #3717 (bản luật đầu).** Hai xe đỗ chéo ở làn bên (#3718, #3724) được tính "cùng làn" vì chỉ đo độ lệch ngang theo hướng xe kia. Trong khi đó 3 xe cùng làn thật (#3703, #3705, #3728) cùng hướng với #3717. **Đã sửa luật:** đo lệch ngang theo hướng của cả hai xe và thêm biểu quyết đa số (số xe ngược chiều phải nhiều hơn số xe cùng chiều). Sau khi sửa, số cờ `R_HUONG` giảm từ 8 xuống 4 và cờ #3717 biến mất.
2. **`R_LOP` · `r1_L2_T.csv` s03f04 #226 · E4.** Car 5,78 × 2,06 × 2,20 m vượt ranh giới Car/Truck của R-99-05. Ảnh BEV cho thấy cụm điểm chỉ dài khoảng 4,7 m: hộp **quá khổ** (đúng ra là E3), chứ không chắc sai lớp. Cờ chỉ đúng chỗ có vấn đề nhưng sai mã. Ở L2, #227 và #229 có cùng kích thước 5,7762 × 2,0583 m với #226; #268 (s01f58) cao 2,69 m. Cả 4 hộp đều bị `R_LOP` gắn cờ.

## Cờ không khớp nhưng có thể là lỗi thật

Hai ca dưới đây giữ nguyên qua cả 3 lượt nên không có trong audit. Cần mở camera để xác nhận:

- **`R_LOP` · L3 s04f28 #10484.** Pedestrian 1,93 × 1,08 × 1,84 m, 386 điểm. Ảnh ngang cho thấy người cao khoảng 1,8 m kèm phần thân xe dài khoảng 1,9 m. Nghi là **Cyclist**, tức lỗi E4 mức nặng theo R-99-07.
- **`R_PTS` · L4 s05f37 #3793.** Car chỉ có **2 điểm** trong hộp, do tác giả vẽ thêm và vẫn còn ở `r1_L4_K2.csv`. Nghi **hộp ma** (E6).

## Ca tự tạo cho luật mới chưa có ca thật (ngoài số đo)

`R_HUONG`, `R_LOP` và `R_TRUNG` chưa có cờ nào khớp audit ở vòng 1. Để minh họa, nhóm dựng `local/ca-tu-tao/ca_tu_tao_s03f54.csv` từ frame s03f54 của `r1_L4_K2.csv` và chạy `checks.py`:

| Ca | Thay đổi | Cờ nhận được |
| --- | --- | --- |
| Ngược đầu | #3703 xoay yaw + 180°, nằm trong làn có 3 xe cùng chiều | `E1 / R_HUONG` trên #3703 ✓ |
| Car quá khổ | #3705 đặt l = 6,0 m, h = 2,4 m | `E4 / R_LOP` trên #3705 ✓ |
| Hộp trùng | chép #3702 thành #99999, dời 0,2 m | `E6 / R_TRUNG` trên #99999 ✓ |

Ở bản gốc của cùng frame (đối chứng), các hộp #3703, #3705 và #3702 không bị gắn cờ.

## Nhận xét

- **Bắt tốt:** `R_DAY` (E2 recall 6/6) và `R_OCC` (E8 recall 6/10). Hai luật này khớp với hai nhóm lỗi lặp lại nhiều nhất: đáy hộp pre-label hở ở L4, và occluded chưa bật ở L4.
- **Ồn:** `R_DAY` 75 cờ và `R_OCC` 90 cờ, phần lớn là Car trong 30 m. Với `R_OCC`, ngưỡng 20% như guideline gắn cờ 511/655 hộp nên nhóm nâng lên 40% bề ngang góc nhìn. Precision thấp một phần vì nhóm chưa thống nhất khi nào bật occluded, xem đề xuất ĐX-01.
- **Không bắt được:** E1 (0/4) và E3 (0/5).
  - E1 trong audit là lệch 33–57°, còn `R_HUONG` chỉ bắt ngược đầu (> 150°). Nhóm đã thử luật so yaw với trục dài cụm điểm: ở ngưỡng 20° chỉ bắt 1/3 lỗi đo được mà sinh 55 cờ khác, nên không đưa vào.
  - E3 trong audit là chiều cao tăng 16–31% nhưng vẫn nằm trong khoảng Bảng 4.3 ±15%, nên `R_SIZE` không gắn cờ.
## Cập nhật theo guideline v1 (Đơn A)

`checks.py` được sửa theo ĐX-05 và ĐX-06: chỉ xét hộp có tâm ≤ 30 m (`RANGE_M = 30`) và `R_SIZE` dùng dung sai ±5% cho Car/Truck/Bus, ±10% cho Pedestrian/Cyclist (`SIZE_TOL`). Các số ở trên là của bản script v0. Bản v1 chạy lại trên cùng dữ liệu vòng 1 ghi ở `script_eval_r1_v1.json` và `flags_eval_r1_v1.csv`:

| | Script v0 (50 m, ±15%) | Script v1 (30 m, ±5%/±10%) |
| --- | --- | --- |
| Dòng audit đối chiếu được | 26 | 16 (10 dòng có hộp > 30 m nằm ngoài phạm vi) |
| Recall | 13/26 = 0,50 | 9/16 = 0,56 |
| Precision tối thiểu | 13/215 = 0,06 | 9/184 = 0,05 |
| Cờ `R_SIZE` | 18, khớp 0 | 47, khớp 1 |

Trên `r1_*_K2.csv`, 114/331 hộp (34%) có tâm > 30 m và phải xóa ở vòng 2. Trong 30 m, số hộp lệch kích thước tăng từ 7/217 (dung sai v0) lên 23/217 (dung sai v1).

- **Dùng làm cổng QC vòng 2:** chạy `checks.py` trên bản vừa lưu trước khi chuyền máy. Ưu tiên xử lý cờ `R_DAY`, `R_OCC`, `R_LOP`, `R_PTS`; cờ nào giữ lại thì ghi lý do trong `audit_log_r2.csv`.

## Vòng 2 (script v1, cổng QC)

Lệnh đo như vòng 1 với `audit_log_r2.csv`, `--round 2 --schedule ket-qua/schedule_r2.csv`, kết quả ở `script_eval_r2.json` và `flags_eval_r2.csv`. Script chạy trên `r2_L<n>_T.csv` và `r2_L<n>_K1.csv`. Hai bản này giống nhau vì K1 không sửa gì, nên mỗi cờ được đếm hai lần.

| | Vòng 2 |
| --- | --- |
| Dòng audit đối chiếu được | 17 (đều ở lượt 3, K2) |
| Recall | 14/17 = 0,82 |
| Precision tối thiểu | 14/96 = 0,15 |
| `R_SIZE` (E3) | 36 cờ, khớp 14; recall E3 14/15 |
| `R_DAY` (E2) | 44 cờ, khớp 0 |
| `R_LOP`, `R_HUONG`, `R_OCC`, `R_PTS`, `R_TAM` | 8 + 2 + 2 + 2 + 2 cờ, khớp 0 |

**Cách đọc các số này:**

- **Recall cao là do quy trình.** Vòng 2 K2 sửa hộp đi theo danh sách cờ, nên phần lớn lỗi tìm thấy tất nhiên trùng cờ. Số này không cho biết script bắt được lỗi mà người kiểm không biết.
- **3 dòng audit không khớp:**
  - #32054: sửa w (E3), nhưng script gắn cờ `R_LOP` (E4).
  - #32156: xóa hộp (E6), script gắn cờ `R_SIZE`/`R_LOP`.
  - #32176: dời tâm (E7), script gắn cờ `R_SIZE`.

  Script chỉ đúng hộp nhưng sai mã lỗi.
- **`R_DAY` khớp 0 vì không có cờ nào được sửa, chưa chắc vì cờ sai.** Đo lại mặt đường sát hộp (vành 2 m và điểm dưới gầm, `local/do_co_r2.py`):
  - 5/22 hộp có đáy cách mặt đường ≤ 0,2 m, tức cờ giả. Nguyên nhân là vành 4 m của `ground_z` lẫn vỉa hè hoặc xe bên cạnh (ví dụ Cyclist #32012 trên vỉa hè cao khoảng 0,75 m).
  - 17 hộp còn lại số đo vẫn hở 0,26–0,60 m, nhưng người kiểm giữ sau khi xem trên CVAT.

  Precision thật của `R_DAY` chỉ xác định được khi so Gold. Hướng cải tiến: ước lượng mặt đường từ vành hẹp và bỏ các phía bị vật che, như cách đo trong `do_co_r2.py`.
- **Cờ còn lại trên bản v1:** 34 cờ, lý do giữ ghi ở `co_con_lai_r2.csv` thay vì `audit_log_r2.csv`, vì nhật ký chỉ ghi lỗi đã xác nhận.
