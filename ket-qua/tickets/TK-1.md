# TK-1 · lo1 dịch ngang toàn lô 0,5 m

- **Mã:** TK-1
- **Batch:** lo1
- **Mức:** chinh
- **Trạng thái:** mở
- **Kiểu:** L-XY
- **Hiện tượng:** mọi box lo1 lệch cùng một vector (−0,375; +0,325) m so với đám điểm; dịch lại thì điểm/box Car tăng 178 → 258 (×1,45), Cyclist ×1,73.
- **Bằng chứng:** `batch_report.json` (batch_rule_xy_shift, n_car=141, n_cyclist=69); `audit_log.csv` vòng 2 lo1: 3/3 box mở thấy đám điểm tràn khỏi cạnh box cùng phía.
- **Ví dụ:** s04f15 p1 (894 → 2775 điểm khi dịch), s03f49 p7 Cyclist, s05f39 p29.
- **Tác động:** 220 box mọi class; Release bản gốc thì IoU giảm mạnh ở vật gần.
- **Đề nghị:** kiểm calib ngoại LiDAR của chuỗi tạo lo1.
- **Đã làm:** `lo1_fixed.json` dịch dx −0,375, dy +0,325 mọi class; hết L-XY.
