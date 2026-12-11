# Pre-label có tiết kiệm công không · Nhóm DaiHa

Frame Day 24 đã đo: s01f08 (phần L1 Day 24; `s01f02` không có trong nhãn Day 24 của nhóm) · bản CSV sau khi sửa: `local/t1_final.csv` (CVAT task 31, job 34) · bản Day 24 v1: `ket-qua/snapshots/r2_L1_K2.csv` của repo Day 24 · lệnh: `python scripts/prelabel.py cost … --frame s01f08`

Pre-label: PointPillars Day 14 với `best_config.json` (score_thr 0,5), 14 box (12 Car, 2 Cyclist).

| So sánh | Giữ nguyên | Sửa | Xóa | Thêm | Công sửa (0,3·xóa + 1·thêm + 0,5·sửa) |
|---|---:|---:|---:|---:|---:|
| pre-label → bản bạn sửa | 7 | 1 | 6 | 3 | 5,3 |
| pre-label → Day 24 v1 | 9 | 1 | 4 | 0 | 1,7 |
| bản bạn sửa → Day 24 v1 | 6 | 2 | 3 | 2 | 3,9 |

Vẽ mới toàn bộ tốn 1 × số box: 11 (bản sửa) và 10 (v1). Sửa pre-label tiết kiệm được 51,8% so với tự vẽ ở bản tôi sửa (5,3 / 11) và 83% nếu sửa đúng như v1 (1,7 / 10). Bản tôi sửa vẫn cách v1 3,9 đơn vị công, chủ yếu vì tôi xóa rồi vẽ lại box thay vì chỉnh box có sẵn.

Một lỗi `checks.py` bắt được: box ma p11, p13, p14 (E6, R_VEGETATION) và p12 (E2 + E1); cả 4 box này đều bị xóa ở v1. Nó cũng bắt p10 (E2, R_DAY): v1 hạ đáy p10 từ z = −0,52 xuống −1,10 m. · Một lỗi nó bỏ sót: p8 ở 39,5 m chỉ có 21 điểm, v1 phải nâng tâm từ z = −0,92 lên −0,68 m nhưng `checks.py` không gắn cờ. Ngoài ra nó không thể bắt vật bị bỏ sót (E5), ví dụ xe tôi vẽ thêm ở (14,0; −25,4). Cờ nhầm: p9 bị gắn E1 + E6 nhưng v1 giữ nguyên p9.

## 3 box tôi tin

| Frame | box_id | Class | pp_score | Vì sao tin |
|---|---|---|---|---|
| s01f08 | p4 | Car | 0,912 | Cách 3,8 m, 3114 điểm trong box; khớp v1 không cần sửa |
| s01f08 | p2 | Car | 0,936 | Cách 12,2 m, 1074 điểm; kích thước 4,59 × 1,70 × 1,43 m đúng xe con; khớp v1 |
| s01f08 | p3 | Car | 0,921 | Cách 21,4 m, 289 điểm; hướng cùng làn với xe xung quanh; khớp v1 |

## 3 box tôi không tin

| Frame | box_id | Class | pp_score | Vì sao không tin |
|---|---|---|---|---|
| s01f08 | p9 | Car | 0,767 | yaw ≈ 6,21 rad, vuông góc với mọi xe khác (≈ 1,57 / 4,71); dài 3,39 m ngắn bất thường; tôi vẽ lại box 4,93 × 2,58 m, yaw 1,58 |
| s01f08 | p10 | Car | 0,706 | Cách 34,7 m, đáy box z = −0,52 m cao hơn mặt đường khoảng 0,6 m (v1 sửa về −1,10) |
| s01f08 | p8 | Car | 0,767 | Cách 39,5 m, chỉ 21 điểm, cao 1,74 m; vị trí lệch, tôi phải dời box về (0,76; 35,0) |

Tôi tin model ở Car gần (< 25 m, ≥ 200 điểm, score > 0,9) vì cả 4 box như vậy (p1–p4) đều khớp v1 không cần sửa. Tôi không tin box score < 0,7: 4/4 box p11–p14 (gồm cả 2 Cyclist) đều là box ma bị xóa ở cả bản tôi sửa và v1. Box xa > 30 m (p8, p10) cần soi lại độ cao.
